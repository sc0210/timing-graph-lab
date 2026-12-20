#include "sta/incremental.hpp"

#include <algorithm>
#include <atomic>
#include <stdexcept>
#include <utility>

namespace tgl {

IncrementalTimer::IncrementalTimer(CsrGraph& g, TimingConstraints c)
    : g_(g),
      c_(std::move(c)),
      rank_(g.num_nodes()),
      mark_(g.num_nodes(), 0),
      in_queue_(g.num_nodes(), 0),
      changed_(g.num_nodes(), 0) {
  TopoResult topo = kahn_topo_sort(g_);
  if (!topo.is_dag) throw std::invalid_argument("IncrementalTimer requires a DAG");
  order_ = std::move(topo.order);
  for (std::uint32_t i = 0; i < order_.size(); ++i) rank_[order_[i]] = i;
  Levels levels = levelize(g_, order_);
  level_.resize(g_.num_nodes());
  for (std::size_t k = 0; k < levels.num_levels(); ++k)
    for (NodeId v : levels.level(k)) level_[v] = static_cast<std::uint32_t>(k);
  bucket_size_.assign(levels.num_levels(), 0);
  level_swept_.assign(levels.num_levels(), 0);
  run_reach_.assign(levels.num_levels(), 0);
  sweep_changed_.assign(g_.num_nodes(), 0);
  reach_fwd_ = level_;
  reach_bwd_ = level_;
  for (NodeId v = 0; v < g_.num_nodes(); ++v)
    for (const Arc& a : g_.fanout(v)) {
      reach_fwd_[v] = std::max(reach_fwd_[v], level_[a.node]);
      reach_bwd_[a.node] = std::min(reach_bwd_[a.node], level_[v]);
    }
  level_offset_ = std::move(levels.offsets);
  level_nodes_ = std::move(levels.nodes);
  bucket_.resize(g_.num_nodes());
  full_recompute();
}

void IncrementalTimer::full_recompute() {
  s_.resize(g_.num_nodes());
  run_full_sta(g_, order_, c_, s_);
}

void IncrementalTimer::reset(const EdgeList& el) {
  for (EdgeId e = 0; e < el.num_edges(); ++e) g_.set_edge_delay(e, el.edges[e].delay);
  seeds_fwd_.clear();
  seeds_bwd_.clear();
  pending_edges_ = 0;
  full_recompute();
}

void IncrementalTimer::set_edge_delay(EdgeId e, Delay d) {
  if (g_.edge_delay(e) == d) return;
  g_.set_edge_delay(e, d);
  seeds_fwd_.push_back(g_.edge_dst(e));  // AT(dst) may change
  seeds_bwd_.push_back(g_.edge_src(e));  // RT(src) may change
  ++pending_edges_;
}

// Every node reachable from seeds (through fanout if forward, else fanin), seeds included.
// Leaves mark_ set for the returned nodes; callers must clear it.
void IncrementalTimer::collect_cone(const std::vector<NodeId>& seeds, bool forward, std::vector<NodeId>& out) {
  out.clear();
  for (NodeId s : seeds)
    if (!mark_[s]) {
      mark_[s] = 1;
      out.push_back(s);
    }
  for (std::size_t i = 0; i < out.size(); ++i) {
    const NodeId v = out[i];
    for (const Arc& a : forward ? g_.fanout(v) : g_.fanin(v))
      if (!mark_[a.node]) {
        mark_[a.node] = 1;
        out.push_back(a.node);
      }
  }
}

AffectedRegion IncrementalTimer::affected_region() {
  AffectedRegion r;
  std::vector<NodeId> fwd, bwd;
  collect_cone(seeds_fwd_, true, fwd);
  r.fwd = fwd.size();
  // Count the union: nodes of the backward cone not already marked by the forward cone.
  for (NodeId v : fwd) changed_[v] = 1;
  for (NodeId v : fwd) mark_[v] = 0;
  collect_cone(seeds_bwd_, false, bwd);
  r.bwd = bwd.size();
  r.either = r.fwd;
  for (NodeId v : bwd) r.either += !changed_[v];
  for (NodeId v : bwd) mark_[v] = 0;
  for (NodeId v : fwd) changed_[v] = 0;
  return r;
}

void IncrementalTimer::mark_changed(NodeId v, Worker& w) {
  if (!changed_[v]) {
    changed_[v] = 1;
    w.changed.push_back(v);
    ++w.st.changed_nodes;
  }
}

bool IncrementalTimer::set_at(NodeId v, Delay nv, Worker& w) {
  ++w.st.forward_evals;
  if (nv == s_.at[v]) return false;
  s_.at[v] = nv;
  s_.slack[v] = s_.rt[v] - nv;
  ++w.st.at_changed;
  mark_changed(v, w);
  return true;
}

bool IncrementalTimer::set_rt(NodeId v, Delay nv, Worker& w) {
  ++w.st.backward_evals;
  if (nv == s_.rt[v]) return false;
  s_.rt[v] = nv;
  s_.slack[v] = nv - s_.at[v];
  ++w.st.rt_changed;
  mark_changed(v, w);
  return true;
}

bool IncrementalTimer::evaluate(bool forward, NodeId v, Worker& w) {
  return forward ? set_at(v, eval_arrival(g_, s_.at, c_, v), w) : set_rt(v, eval_required(g_, s_.rt, c_, v), w);
}

// One thread's share of a bucket. `nodes` are disjoint between threads and all on one level, so
// values, slack and changed_ are written by one thread each and read only at later levels, after
// the pool's barrier. Dependents may be shared: the first thread to set the flag queues the node.
void IncrementalTimer::evaluate_shared(bool forward, std::span<const NodeId> nodes, Worker& w) {
  // Queue nodes in batches per level: one atomic add on the bucket size for up to kBatch nodes.
  constexpr std::uint32_t kBatch = 64;
  NodeId batch[kBatch];
  std::uint32_t used = 0, batch_level = 0;
  auto flush = [&] {
    if (used == 0) return;
    const std::uint32_t at = std::atomic_ref(bucket_size_[batch_level]).fetch_add(used, std::memory_order_relaxed);
    std::copy_n(batch, used, bucket_.begin() + level_offset_[batch_level] + at);
    w.queued += used;
    used = 0;
  };
  for (NodeId v : nodes) {
    std::atomic_ref(in_queue_[v]).store(0, std::memory_order_relaxed);
    if (!evaluate(forward, v, w)) continue;
    for (const Arc& a : forward ? g_.fanout(v) : g_.fanin(v)) {
      std::atomic_ref flag(in_queue_[a.node]);
      // The plain load first: most dependents of a wide change are already queued.
      if (flag.load(std::memory_order_relaxed) || flag.exchange(1, std::memory_order_relaxed)) continue;
      if (level_[a.node] != batch_level || used == kBatch) {
        flush();
        batch_level = level_[a.node];
      }
      batch[used++] = a.node;
    }
  }
  flush();
}

// Evaluates every node of a level slice; a changed node extends w.reach instead of queuing.
// It writes neither slack nor a changed list: update() recomputes slack on swept levels and
// clears changed_ whole. Unchanged nodes keep their bits.
// sweep_changed_ is rewritten for every position of the slice, so it says what this visit changed.
// It is indexed by position in level_nodes_, so these writes are sequential on every layout.
// Everything else is written only for changed nodes: val[v] and changed_[v] are random accesses on
// csr, and doing them for every node (as selects, which a store on every node had led GCC to emit)
// made csr sweeps 10-30 % slower at equal work.
template <bool Forward>
void IncrementalTimer::sweep_level(std::span<const NodeId> nodes, Worker& w) {
  std::vector<Delay>& val = Forward ? s_.at : s_.rt;
  const std::vector<std::uint32_t>& reach = Forward ? reach_fwd_ : reach_bwd_;
  std::uint64_t changed = 0, newly = 0;
  std::int64_t r = w.reach;
  std::uint8_t* const flag = sweep_changed_.data() + (nodes.data() - level_nodes_.data());
  for (std::size_t i = 0; i < nodes.size(); ++i) {
    const NodeId v = nodes[i];
    const Delay nv = Forward ? eval_arrival(g_, s_.at, c_, v) : eval_required(g_, s_.rt, c_, v);
    const bool c = nv != val[v];
    flag[i] = static_cast<std::uint8_t>(c);
    if (!c) continue;
    val[v] = nv;
    ++changed;
    newly += !changed_[v];
    changed_[v] = 1;
    r = Forward ? std::max<std::int64_t>(r, reach[v]) : std::min<std::int64_t>(r, reach[v]);
  }
  w.reach = r;
  w.level_changed = changed;
  (Forward ? w.st.forward_evals : w.st.backward_evals) += nodes.size();
  (Forward ? w.st.at_changed : w.st.rt_changed) += changed;
  w.st.changed_nodes += newly;
}

void IncrementalTimer::propagate_buckets(bool forward, LevelPool* pool, bool hybrid) {
  const std::vector<NodeId>& seeds = forward ? seeds_fwd_ : seeds_bwd_;
  if (seeds.empty()) return;
  std::size_t queued = 0;
  auto schedule = [&](NodeId v) {
    if (in_queue_[v]) return;
    in_queue_[v] = 1;
    const std::uint32_t k = level_[v];
    bucket_[level_offset_[k] + bucket_size_[k]++] = v;
    ++queued;
  };
  std::uint32_t k = level_[seeds.front()];
  for (NodeId v : seeds) {
    schedule(v);
    k = forward ? std::min(k, level_[v]) : std::max(k, level_[v]);
  }
  const std::size_t threads = pool ? static_cast<std::size_t>(pool->size()) : 1;
  // Sweeping: every level up to `reach` (down to, backward) is evaluated whole.
  bool sweeping = false;
  std::int64_t reach = 0;
  // Ends the sweep after level `last`. With requeue, nodes the sweep changed queue their dependents
  // past `last`: those at `last` or before have been swept already.
  auto end_sweep = [&](std::uint32_t last, bool requeue) {
    if (requeue)
      for (std::uint32_t j : sweep_run_) {
        if (forward ? run_reach_[j] <= last : run_reach_[j] >= last) continue;
        for (std::size_t i = level_offset_[j]; i < level_offset_[j + 1]; ++i) {
          if (!sweep_changed_[i]) continue;
          const NodeId v = level_nodes_[i];
          for (const Arc& a : forward ? g_.fanout(v) : g_.fanin(v))
            if (forward ? level_[a.node] > last : level_[a.node] < last) schedule(a.node);
        }
      }
    sweep_run_.clear();
    sweeping = false;
  };
  // Evaluating level k only schedules nodes at later levels, so its bucket is final when visited.
  for (; queued > 0 || sweeping; forward ? ++k : --k) {
    const std::span<const NodeId> nodes(bucket_.data() + level_offset_[k], bucket_size_[k]);
    const std::size_t width = level_offset_[k + 1] - level_offset_[k];
    if (hybrid && !sweeping && !nodes.empty() &&
        static_cast<double>(nodes.size()) >= dense_fraction_ * static_cast<double>(width)) {
      sweeping = true;
      reach = k;
    }
    if (sweeping) {
      for (NodeId v : nodes) in_queue_[v] = 0;  // all of them are evaluated by the sweep
      if (!level_swept_[k]) level_swept_[k] = 1, swept_levels_.push_back(k);
      sweep_run_.push_back(k);
      queued -= nodes.size();
      bucket_size_[k] = 0;
      const std::span<const NodeId> level(level_nodes_.data() + level_offset_[k], width);
      const std::size_t parts = std::min(threads, (width + grain_ - 1) / grain_);
      // Each level's own reach starts at k, so run_reach_ says which levels feed past later ones.
      std::int64_t lreach = k;
      std::size_t lchanged = 0;
      auto sweep = [&](std::span<const NodeId> slice, Worker& w) {
        w.reach = k;
        forward ? sweep_level<true>(slice, w) : sweep_level<false>(slice, w);
      };
      if (parts > 1) {
        pool->run_all([&](int id) {
          const auto i = static_cast<std::size_t>(id);
          if (i >= parts) return;
          const std::size_t b = width * i / parts, e = width * (i + 1) / parts;
          sweep(level.subspan(b, e - b), workers_[i]);
        });
      } else {
        sweep(level, workers_[0]);
      }
      for (std::size_t i = 0; i < parts; ++i) {
        lreach = forward ? std::max(lreach, workers_[i].reach) : std::min(lreach, workers_[i].reach);
        lchanged += workers_[i].level_changed;
      }
      run_reach_[k] = static_cast<std::uint32_t>(lreach);
      reach = forward ? std::max(reach, lreach) : std::min(reach, lreach);
      if (forward ? reach <= k : reach >= k)
        end_sweep(k, false);  // nothing changed feeds a level past k: the buckets hold the rest
      else if (static_cast<double>(lchanged) < dense_exit_ * static_cast<double>(width))
        end_sweep(k, true);  // the change is thinning out: back to buckets
      continue;
    }
    const std::size_t parts = std::min(threads, (nodes.size() + grain_ - 1) / grain_);
    if (parts > 1) {
      pool->run_all([&](int id) {
        const auto i = static_cast<std::size_t>(id);
        if (i >= parts) return;
        const std::size_t b = nodes.size() * i / parts, e = nodes.size() * (i + 1) / parts;
        evaluate_shared(forward, nodes.subspan(b, e - b), workers_[i]);
      });
      for (std::size_t i = 0; i < parts; ++i) queued += std::exchange(workers_[i].queued, 0);
    } else {
      for (NodeId v : nodes) {
        in_queue_[v] = 0;
        if (evaluate(forward, v, workers_[0]))
          for (const Arc& a : forward ? g_.fanout(v) : g_.fanin(v)) schedule(a.node);
      }
    }
    queued -= nodes.size();
    bucket_size_[k] = 0;
  }
}

// After sweeps: slack = rt - at on every swept level (other nodes kept theirs current) and
// changed_ cleared whole, since sweeps flag changed nodes without listing them.
void IncrementalTimer::finish_sweeps(LevelPool* pool) {
  const std::size_t threads = pool ? static_cast<std::size_t>(pool->size()) : 1;
  auto slack = [&](std::size_t part, std::size_t parts) {
    for (std::uint32_t k : swept_levels_) {
      const std::size_t b = level_offset_[k], n = level_offset_[k + 1] - b;
      for (std::size_t i = b + n * part / parts, e = b + n * (part + 1) / parts; i < e; ++i) {
        const NodeId v = level_nodes_[i];
        s_.slack[v] = s_.rt[v] - s_.at[v];
      }
    }
  };
  std::size_t swept_nodes = 0;
  for (std::uint32_t k : swept_levels_) swept_nodes += level_offset_[k + 1] - level_offset_[k];
  const std::size_t parts = std::min(threads, (swept_nodes + grain_ - 1) / grain_);
  if (parts > 1)
    pool->run_all([&](int id) {
      if (static_cast<std::size_t>(id) < parts) slack(static_cast<std::size_t>(id), parts);
    });
  else
    slack(0, 1);
  for (std::uint32_t k : swept_levels_) level_swept_[k] = 0;
  swept_levels_.clear();
  std::fill(changed_.begin(), changed_.end(), std::uint8_t{0});
}

IncrementalStats IncrementalTimer::update(IncMode mode, LevelPool* pool) {
  const bool parallel = mode == IncMode::ParallelBuckets || mode == IncMode::ParallelHybrid;
  if (parallel && !pool) throw std::invalid_argument("parallel incremental modes need a LevelPool");
  if (parallel && workers_.size() < static_cast<std::size_t>(pool->size()))
    workers_.resize(static_cast<std::size_t>(pool->size()));
  Worker& w = workers_[0];
  w.st.updated_edges = pending_edges_;
  // AT and RT do not depend on each other, so the two passes are independent.
  if (mode == IncMode::Conservative) {
    std::vector<NodeId> region;
    auto by_rank = [this](NodeId a, NodeId b) { return rank_[a] < rank_[b]; };
    collect_cone(seeds_fwd_, true, region);
    w.st.affected_fwd = region.size();
    for (NodeId v : region) mark_[v] = 0;
    std::sort(region.begin(), region.end(), by_rank);
    for (NodeId v : region) evaluate(true, v, w);

    collect_cone(seeds_bwd_, false, region);
    w.st.affected_bwd = region.size();
    for (NodeId v : region) mark_[v] = 0;
    std::sort(region.begin(), region.end(), [&](NodeId a, NodeId b) { return by_rank(b, a); });
    for (NodeId v : region) evaluate(false, v, w);
  } else if (mode != IncMode::EarlyStop) {
    LevelPool* p = parallel ? pool : nullptr;
    const bool hybrid = mode == IncMode::HybridBuckets || mode == IncMode::ParallelHybrid;
    propagate_buckets(true, p, hybrid);
    propagate_buckets(false, p, hybrid);
  } else {
    std::priority_queue<std::uint32_t, std::vector<std::uint32_t>, std::greater<>> fwd;  // min rank first
    for (NodeId v : seeds_fwd_)
      if (!in_queue_[v]) in_queue_[v] = 1, fwd.push(rank_[v]);
    while (!fwd.empty()) {
      const NodeId v = order_[fwd.top()];
      fwd.pop();
      in_queue_[v] = 0;
      if (evaluate(true, v, w))
        for (const Arc& a : g_.fanout(v))
          if (!in_queue_[a.node]) in_queue_[a.node] = 1, fwd.push(rank_[a.node]);
    }
    std::priority_queue<std::uint32_t> bwd;  // max rank first
    for (NodeId v : seeds_bwd_)
      if (!in_queue_[v]) in_queue_[v] = 1, bwd.push(rank_[v]);
    while (!bwd.empty()) {
      const NodeId v = order_[bwd.top()];
      bwd.pop();
      in_queue_[v] = 0;
      if (evaluate(false, v, w))
        for (const Arc& a : g_.fanin(v))
          if (!in_queue_[a.node]) in_queue_[a.node] = 1, bwd.push(rank_[a.node]);
    }
  }
  const bool swept = !swept_levels_.empty();
  if (swept) finish_sweeps(parallel ? pool : nullptr);
  IncrementalStats st;
  for (Worker& x : workers_) {
    if (!swept)
      for (NodeId v : x.changed) changed_[v] = 0;
    x.changed.clear();
    st.updated_edges += x.st.updated_edges;
    st.affected_fwd += x.st.affected_fwd;
    st.affected_bwd += x.st.affected_bwd;
    st.forward_evals += x.st.forward_evals;
    st.backward_evals += x.st.backward_evals;
    st.at_changed += x.st.at_changed;
    st.rt_changed += x.st.rt_changed;
    st.changed_nodes += x.st.changed_nodes;
    x.st = {};
  }
  seeds_fwd_.clear();
  seeds_bwd_.clear();
  pending_edges_ = 0;
  return st;
}

}  // namespace tgl
