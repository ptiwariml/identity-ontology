# Agent Identity Architecture

A practical blueprint for identity management in agentic AI systems.

## The Problem

Most enterprises treat AI agents like users with API keys. They're not. Agents spawn sub-agents, delegate authority, run 24/7 without session boundaries, and authenticate across multiple IDPs with no unified view. When something breaks, nobody can answer: "which agent accessed what, when, and under whose authority?"

## What's Here

### V3: Agent Identity Architecture (Current)

**20 concepts. 37 relationships. 3 layers. Implementable.**

| File | Description |
|------|-------------|
| [`output/v3/agent_identity_v3.md`](output/v3/agent_identity_v3.md) | Shareable architecture document |
| [`output/v3/ontology_viz.html`](output/v3/ontology_viz.html) | Interactive filterable ontology visualization |
| [`output/v3/example_trace.html`](output/v3/example_trace.html) | Agent execution trace with identity control/data plane |
| [`output/v3/agent_identity_v3.json`](output/v3/agent_identity_v3.json) | Machine-readable graph (20 nodes, 37 edges) |

**Quick start:** Open `agent_identity_v3.md` for the architecture, or `ontology_viz.html` for the interactive graph.

### V2: Identity Fabric Ontology (Research)

Comprehensive 103-node, 168-edge, 6-layer ontology using the "identity fabric" metaphor. Useful as a research artifact and reference, but deliberately over-complete for implementation purposes. V3 distills V2's 103 concepts down to the 20 that matter.

| File | Description |
|------|-------------|
| [`output/v2/identity_fabric_v2.html`](output/v2/identity_fabric_v2.html) | Interactive D3.js visualization (103 nodes, 6 concentric rings) |
| [`output/v2/identity_fabric_v2_graph.json`](output/v2/identity_fabric_v2_graph.json) | Full graph data |

### Analysis

| File | Description |
|------|-------------|
| [`tasks/deep-analysis/analysis.md`](tasks/deep-analysis/analysis.md) | Multi-dimensional complexity analysis (why V2's 103 nodes → V3's 20) |

## Architecture at a Glance

```
┌─────────────────────────────────────────────────────────┐
│  Patterns: Composed Behaviors                           │
│  Attestation · Ephemeral Identity · Delegated Identity  │
│  Continuous Verification · Scope Attenuation            │
├─────────────────────────────────────────────────────────┤
│  Functions: Security Operations                         │
│  AuthN · AuthZ · Policy · Delegation · Scope Boundary   │
│  Credential Store · Token Lifecycle · Audit             │
│  Federation · Human Approval Gate · Discovery           │
├─────────────────────────────────────────────────────────┤
│  Core: Identity Primitives                              │
│  Agent Identity · Workload Identity                     │
│  Root of Trust · Identity Lifecycle                     │
└─────────────────────────────────────────────────────────┘
```

## V2 → V3 Evolution

| Metric | V2 | V3 |
|--------|----|----|
| Nodes | 103 | **20** |
| Edges | 168 | **37** |
| Edge types | 17 | **10** |
| Layers | 6 | **3** |
| Metaphor | Textile fabric | **None (plain arch)** |
| Implementable? | Research artifact | **Engineering blueprint** |

## Industry Context

- `crowd_speak.txt` — Industry perspectives on agent identity challenges

## License

MIT
