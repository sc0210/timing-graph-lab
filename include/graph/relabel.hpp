#pragma once
// Node renumbering for memory locality. Propagation visits nodes in topological order; when
// ids follow that order, AT/RT and the CSR arrays are walked almost sequentially instead of at
// random. (Tatum does the same in TimingGraph::optimize_layout.)
//
// The Kahn order is the order to use: its FIFO queue pops nodes by non-decreasing level, so new
// ids are grouped by level, and Kahn on the renumbered graph visits 0, 1, 2, ...
//
// Edges keep their position in the list, hence their EdgeId: delay updates address the same
// edge in both graphs.
#include <span>
#include <vector>

#include "graph/edge_list.hpp"
#include "sta/timing_state.hpp"

namespace tgl {

struct Relabeling {
  EdgeList el;
  std::vector<NodeId> new_id;  // indexed by original id
};

// `order` must be a permutation of all nodes; order[i] becomes node i.
inline Relabeling relabel_by_order(const EdgeList& el, std::span<const NodeId> order) {
  Relabeling r;
  r.new_id.resize(el.num_nodes);
  for (NodeId i = 0; i < el.num_nodes; ++i) r.new_id[order[i]] = i;
  r.el.num_nodes = el.num_nodes;
  r.el.edges.reserve(el.num_edges());
  for (const Edge& e : el.edges) r.el.edges.push_back({r.new_id[e.src], r.new_id[e.dst], e.delay});
  return r;
}

// Moves per-node values from original to new ids (an empty vector stays empty).
inline std::vector<Delay> relabel_values(const std::vector<Delay>& values, const std::vector<NodeId>& new_id) {
  std::vector<Delay> out(values.size());
  for (std::size_t v = 0; v < values.size(); ++v) out[new_id[v]] = values[v];
  return out;
}

inline TimingConstraints relabel_constraints(const TimingConstraints& c, const std::vector<NodeId>& new_id) {
  return {c.default_arrival, c.default_required, relabel_values(c.arrival_override, new_id),
          relabel_values(c.required_override, new_id)};
}

inline TimingState relabel_state(const TimingState& s, const std::vector<NodeId>& new_id) {
  return {relabel_values(s.at, new_id), relabel_values(s.rt, new_id), relabel_values(s.slack, new_id)};
}

}  // namespace tgl
