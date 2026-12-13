#pragma once
// Incremental STA after edge-delay changes on a fixed-topology CsrGraph (plan §6.4, §6.5).
//
// A delay change on edge (u, v) can change AT only for v and its transitive fanout,
// and RT only for u and its transitive fanin. Two strategies are provided so that
// "shrinking the recomputed region" and "shrinking work inside the region" can be
// measured separately:
//
//   Conservative - collect the whole reachable region from the changed edges
//                  (fanout cone for AT, fanin cone for RT), sort it by topological
//                  rank, and recompute every node in it from all of its inputs.
//   EarlyStop    - event-driven: a priority queue keyed by topological rank;
//                  a node's dependents are scheduled only if its value changed.
//   LevelBuckets - EarlyStop with one bucket per level instead of the priority queue, so
//                  scheduling a node is O(1). Dependents are always at a later level, so
//                  visiting buckets level by level is a valid order. Evaluates exactly the
//                  same nodes as EarlyStop: the two differ only in queue cost.
//   ParallelBuckets - LevelBuckets on a LevelPool: a bucket wider than the grain is split
//                  between the threads, narrower ones stay on the calling thread. Nodes of
//                  one level never depend on each other, so the only shared writes are the
//                  "already queued" flags and the bucket sizes, which are atomic. Same nodes
//                  evaluated and same values as LevelBuckets for any thread count.
//
// All recompute a node from ALL of its fanin (fanout for RT), never just the
// modified edge, because another path may still determine the max/min.
#include <cstdint>
#include <queue>
#include <span>
#include <vector>

#include "graph/csr_graph.hpp"
#include "sta/level_pool.hpp"
#include "sta/required.hpp"

namespace tgl {

enum class IncMode { Conservative, EarlyStop, LevelBuckets, ParallelBuckets };

struct IncrementalStats {
  std::uint64_t updated_edges = 0;   // set_edge_delay calls that changed a delay
  std::uint64_t affected_fwd = 0;    // nodes in the AT region (Conservative only; see affected_region())
  std::uint64_t affected_bwd = 0;    // nodes in the RT region (Conservative only)
  std::uint64_t forward_evals = 0;   // nodes whose AT was recomputed
  std::uint64_t backward_evals = 0;  // nodes whose RT was recomputed
  std::uint64_t at_changed = 0;
  std::uint64_t rt_changed = 0;
  std::uint64_t changed_nodes = 0;  // nodes whose AT or RT (hence slack) changed
};

struct AffectedRegion {
  std::uint64_t fwd = 0, bwd = 0, either = 0;
};

class IncrementalTimer {
 public:
  // Runs a full STA to initialize. `g` must outlive the timer and stay a DAG.
  IncrementalTimer(CsrGraph& g, TimingConstraints c);

  // Changes one edge delay; the timing is stale until update() is called.
  void set_edge_delay(EdgeId e, Delay d);
  // Size of the region the pending changes could affect (does not modify state).
  AffectedRegion affected_region();
  // Propagates all pending changes. ParallelBuckets needs `pool`; the other modes ignore it.
  IncrementalStats update(IncMode mode = IncMode::EarlyStop, LevelPool* pool = nullptr);
  // Minimum nodes per thread in ParallelBuckets (>= 1). Tests lower it to run small graphs in parallel.
  void set_parallel_grain(std::size_t grain) { grain_ = grain < 1 ? 1 : grain; }
  // Recomputes everything from scratch with the cached topological order (Full Recompute baseline).
  void full_recompute();
  // Restores every delay from `el`, drops pending changes and recomputes (per-repetition reset).
  void reset(const EdgeList& el);

  const TimingState& state() const { return s_; }
  const std::vector<NodeId>& topo_order() const { return order_; }

 private:
  void collect_cone(const std::vector<NodeId>& seeds, bool forward, std::vector<NodeId>& out);
  // Counters and changed nodes of one thread; a cache line of its own avoids false sharing.
  struct alignas(64) Worker {
    IncrementalStats st;
    std::vector<NodeId> changed;
    std::size_t queued = 0;  // nodes this thread queued in the current bucket
  };

  void propagate_buckets(bool forward, LevelPool* pool);
  void evaluate_shared(bool forward, std::span<const NodeId> nodes, Worker& w);
  bool evaluate(bool forward, NodeId v, Worker& w);
  bool set_at(NodeId v, Delay nv, Worker& w);
  bool set_rt(NodeId v, Delay nv, Worker& w);
  void mark_changed(NodeId v, Worker& w);

  CsrGraph& g_;
  TimingConstraints c_;
  TimingState s_;
  std::vector<NodeId> order_;
  std::vector<std::uint32_t> rank_;
  // LevelBuckets: level k owns bucket_[level_offset_[k] .. level_offset_[k + 1]), which is as
  // large as the level, so it can never overflow; bucket_size_[k] entries are in use.
  std::vector<std::uint32_t> level_, level_offset_, bucket_size_;
  std::vector<NodeId> bucket_;
  std::vector<NodeId> seeds_fwd_, seeds_bwd_;  // pending: dst / src of changed edges
  std::uint64_t pending_edges_ = 0;
  // Scratch flags, all zero between calls.
  std::vector<std::uint8_t> mark_, in_queue_, changed_;
  std::vector<Worker> workers_{1};  // [0] belongs to the calling thread
  std::size_t grain_ = LevelPool::kGrain;
};

}  // namespace tgl
