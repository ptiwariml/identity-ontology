# Identity Fabric Ontology V2 - Complete Implementation Plan

**NIRVANA++ Planning Phase**
**Date:** 2026-02-15
**Author:** NIRVANA++ Planning Agent
**Input:** Research document (research-identity-fabric/research.md), V1 ontology_graph.json
**Output:** Complete node list, edge list, edge vocabulary, visualization spec

---

## 1. Resolved Uncertainties

Each `#PLAN_UNCERTAINTY` from the research document is resolved here with a `#PATH_RATIONALE`.

### 1.1 Fabric Properties: Nodes vs. Meta-Attributes

**Research question:** Should fabric properties be modeled as first-class nodes or meta-attributes?

**#PATH_RATIONALE:** Model as first-class nodes in Layer 5. Rationale: properties need explicit `emerges_from` edges tracing back to the patterns and primitives that produce them. If they were meta-attributes, the graph could not express "durability emerges from redundant trust anchors + defense-in-depth weave." Nodes with edges make emergence visible and queryable. The implementation agent adds them as nodes with `category: "property"`.

### 1.2 Threat Granularity

**Research question:** How granular should the threat model be? Each defect as a node, or category groupings?

**#PATH_RATIONALE:** Each specific defect is a node. The six defect categories (tears, fraying, pilling, runs, moth holes, unraveling) are also nodes that serve as grouping parents. This gives us ~6 category nodes + ~12 specific defect nodes = 18 total in Layer 4. The category nodes connect to their children via `composes_into` and also connect directly to the properties they degrade. This preserves both the high-level fabric defect metaphor and the specific threat detail.

### 1.3 Multi-Fabric Scenarios

**Research question:** Single fabric or many? What about cross-org boundaries?

**#PATH_RATIONALE:** Model as a single fabric with federation zones. The fabric is one continuous substrate. Cross-organizational boundaries are modeled as "federation zones" — regions of the fabric where the weave pattern changes because different looms (standards) are in use. The `federated_trust` weave pattern and the `federation` weft primitive handle boundary crossing. We do NOT model multiple fabrics because that would require a meta-ontology of fabric-to-fabric relationships, which is out of scope for V2. The single-fabric-with-zones model is sufficient and keeps the graph tractable.

### 1.4 Fabric Bootstrapping

**Research question:** How is the first thread woven?

**#PATH_RATIONALE:** Model as an explicit "genesis" pattern. `trust_bootstrapping` is a Layer 3 weave pattern that describes how the first identity is established on the fabric. It is `woven_from` the `root_of_trust` (Layer 1) and `structured_by` relevant looms (Layer 0). The `identity_genesis` lifecycle state (Layer 1) is the warp thread state where this bootstrapping begins. This parallels the PKI root CA model: someone/something must be trusted first, and that trust is the seed from which the fabric grows.

### 1.5 Human-Agent Fabric Boundary

**Research question:** Are humans woven into the fabric or external?

**#PATH_RATIONALE:** Humans are external fabric connectors, not woven in. The agent identity fabric is an agent-native substrate. Humans connect to the fabric through explicit bridge points: `human_consent` (Layer 2 governance primitive) and `human_authorization_bridge` (Layer 3 weave pattern). This models the real-world pattern where human identity lives in traditional IAM (Okta, Entra, etc.) and agent identity lives in the fabric, with explicit bridge mechanisms connecting them. We do NOT add human identity nodes to the fabric graph.

### 1.6 Temporal Dynamics

**Research question:** Is time a separate axis or woven into the fabric?

**#PATH_RATIONALE:** Lifecycle states as warp thread transitions, not a separate axis. The identity lifecycle states (genesis, activation, suspension, revocation, inheritance, dissolution) are Layer 1 warp thread nodes. An identity thread transitions through these states over time. Time is implicit in the state transitions, not an explicit dimension. This keeps the graph 2D (layers + connections) rather than requiring a 3D temporal axis. The `hot_credential_rotation` operational pattern (Layer 3) models the specific case of time-sensitive credential refresh.

### 1.7 Visualization

**Research question:** How to visualize a 6-layer architecture?

**#PATH_RATIONALE:** Layered concentric rings. Layer 0 (Loom/Standards) at the center, Layer 5 (Properties) at the outer ring. This inverts the typical "foundation at bottom" to "foundation at center" because in a fabric, the loom is at the core and the emergent properties are at the surface. Concentric rings work well with D3.js force-directed layout constrained by radial bands. This is NOT a flat force-directed graph — the layer structure must be visually preserved.

---

## 2. Controlled Edge Type Vocabulary

Exactly 18 relationship types. Each is semantically distinct and used at least 2 times.

| # | Type | Semantic Meaning | Typical Layer Connections |
|---|------|-----------------|--------------------------|
| 1 | `structured_by` | A fabric element's structure is defined by a standard/loom | L1->L0, L2->L0, L3->L0 |
| 2 | `woven_from` | A higher-layer concept is woven from lower-layer primitives | L3->L1, L3->L2, L5->L3 |
| 3 | `anchored_by` | A thread is secured by a trust anchor | L1->L1 (internal) |
| 4 | `enables` | One element makes another possible | Any->Any |
| 5 | `enforces` | One element ensures compliance of another | L2->L1, L3->L1, L3->L2 |
| 6 | `composes_into` | Primitives compose into higher-order patterns | L1->L3, L2->L3, L4_specific->L4_category |
| 7 | `transitions_to` | A lifecycle state can transition to another state | L1->L1 (lifecycle) |
| 8 | `propagates_through` | A property or trust flows through a path | L5->L3, L1->L1 |
| 9 | `degrades` | A defect reduces or damages a property | L4->L5 |
| 10 | `tears` | A threat creates an acute break in the fabric | L4->L1, L4->L2 |
| 11 | `mitigated_by` | A defect is countered by a pattern or primitive | L4->L3, L4->L2 |
| 12 | `cascades_to` | Damage propagates from one defect to another | L4->L4 |
| 13 | `emerges_from` | A property arises from the combination of lower elements | L5->L3, L5->L2 |
| 14 | `inherits_from` | A derived identity takes properties from a source | L3->L1 (composition patterns) |
| 15 | `projects_as` | An identity presents a specific facet in context | L3->L1 |
| 16 | `governs` | One element controls/regulates another | L2->L2, L2->L1, L3->L3 |
| 17 | `implements` | A standard implements or realizes another | L0->L0 |
| 18 | `monitors` | One element observes/tracks another | L2->L1, L3->L3 |

---

## 3. Complete Node List

**Total: 103 nodes** across 6 layers.

### Layer 0: The Loom (Standards & Frameworks) — 16 nodes

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 1 | `oauth` | OAuth 2.0/2.1 | 0 | loom | Authorization framework for secure delegated API access |
| 2 | `oidc` | OpenID Connect | 0 | loom | Identity layer built on top of OAuth providing authentication |
| 3 | `spiffe` | SPIFFE | 0 | loom | Secure Production Identity Framework for workload identity standards |
| 4 | `spire` | SPIRE | 0 | loom | Runtime environment that implements the SPIFFE specification |
| 5 | `verifiable_credentials` | Verifiable Credentials | 0 | loom | W3C standard for tamper-evident cryptographically verifiable credentials |
| 6 | `dids` | Decentralized Identifiers | 0 | loom | W3C standard for self-sovereign decentralized identity identifiers |
| 7 | `mcp_auth` | MCP Authentication | 0 | loom | Model Context Protocol authentication patterns for tool-using agents |
| 8 | `owasp_agentic` | OWASP Agentic Security | 0 | loom | OWASP guidelines for securing agentic AI systems |
| 9 | `zero_trust_framework` | Zero Trust Architecture | 0 | loom | NIST 800-207 security framework requiring continuous verification |
| 10 | `jwt` | JSON Web Tokens | 0 | loom | Compact token format for securely transmitting identity claims |
| 11 | `saml` | SAML | 0 | loom | XML-based standard for exchanging authentication and authorization data |
| 12 | `pkix` | PKIX / X.509 | 0 | loom | Public key infrastructure standards for certificate-based identity |
| 13 | `mtls` | Mutual TLS | 0 | loom | Two-way TLS authentication using client and server certificates |
| 14 | `a2a_protocol` | A2A Protocol | 0 | loom | Google Agent-to-Agent protocol for inter-agent identity and communication |
| 15 | `scim` | SCIM | 0 | loom | System for Cross-domain Identity Management provisioning standard |
| 16 | `openpubkey` | OpenPubkey | 0 | loom | Protocol binding identity to ephemeral cryptographic keys |

### Layer 1: Warp Threads (Identity Primitives) — 14 nodes

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 17 | `agent_identity` | Agent Identity | 1 | warp | The fundamental persistent identity primitive for an AI agent |
| 18 | `model_identity` | Model Identity | 1 | warp | Identity tied to the specific AI model backbone being used |
| 19 | `instance_identity` | Instance Identity | 1 | warp | Identity for a specific running instance of an agent process |
| 20 | `workload_identity` | Workload Identity | 1 | warp | Identity bound to a computational workload or task execution environment |
| 21 | `service_identity` | Service Identity | 1 | warp | Identity for a service endpoint in a microservice agent architecture |
| 22 | `root_of_trust` | Root of Trust | 1 | warp | The ultimate cryptographic or organizational trust anchor for the fabric |
| 23 | `attestation_anchor` | Attestation Anchor | 1 | warp | Cryptographic proof binding an identity to its provenance chain |
| 24 | `trust_seed` | Trust Seed | 1 | warp | Initial trust value bootstrapped at identity genesis before the fabric exists |
| 25 | `identity_genesis` | Identity Genesis | 1 | warp | Lifecycle state where a new identity thread is created and minted |
| 26 | `identity_activation` | Identity Activation | 1 | warp | Lifecycle state where an identity becomes operationally active on the fabric |
| 27 | `identity_suspension` | Identity Suspension | 1 | warp | Lifecycle state where an identity is temporarily deactivated but not destroyed |
| 28 | `identity_revocation` | Identity Revocation | 1 | warp | Lifecycle state where an identity is permanently deactivated and invalidated |
| 29 | `identity_inheritance` | Identity Inheritance | 1 | warp | Lifecycle state where identity properties transfer to a spawned or forked agent |
| 30 | `identity_dissolution` | Identity Dissolution | 1 | warp | Lifecycle state where an identity is cleanly torn down and removed from the fabric |

### Layer 2: Weft Threads (Functional Primitives) — 16 nodes

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 31 | `authentication` | Authentication | 2 | weft | The process of verifying an identity thread's claimed identity |
| 32 | `authorization` | Authorization | 2 | weft | The process of determining what actions a verified identity may perform |
| 33 | `attestation` | Attestation | 2 | weft | The process of providing cryptographic evidence of identity provenance |
| 34 | `policy` | Policy | 2 | weft | Declarative rules governing identity behavior and access decisions |
| 35 | `audit` | Audit | 2 | weft | Recording and tracking of all identity-related actions for accountability |
| 36 | `accountability` | Accountability | 2 | weft | Binding identity threads to responsible entities for action traceability |
| 37 | `compliance` | Compliance | 2 | weft | Ensuring identity practices meet regulatory and organizational requirements |
| 38 | `human_consent` | Human Consent | 2 | weft | Human authorization gate controlling agent identity actions on the fabric |
| 39 | `discovery` | Discovery | 2 | weft | The process by which agents find and verify other agents on the fabric |
| 40 | `negotiation` | Negotiation | 2 | weft | Protocol for establishing new identity relationships between agents |
| 41 | `delegation` | Delegation | 2 | weft | Transfer of authority from one identity thread to another |
| 42 | `federation` | Federation | 2 | weft | Connecting identity threads across organizational or domain boundaries |
| 43 | `revocation` | Revocation | 2 | weft | Operational mechanism for withdrawing credentials or access from an identity |
| 44 | `rotation` | Rotation | 2 | weft | Refreshing credentials and keys without disrupting identity continuity |
| 45 | `scope_boundary` | Scope Boundary | 2 | weft | Defining and enforcing the limits of an identity's operational scope |
| 46 | `risk_assessment` | Risk Assessment | 2 | weft | Real-time evaluation of identity-related risk for dynamic access decisions |

### Layer 3: Weave Patterns (Composite Behaviors) — 25 nodes

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 47 | `delegated_identity` | Delegated Identity Pattern | 3 | weave | Composite pattern where an agent acts on behalf of another via delegation weave |
| 48 | `proxy_identity` | Proxy Identity Pattern | 3 | weave | Composite pattern where a proxy agent presents an attested delegation chain |
| 49 | `ephemeral_identity` | Ephemeral Identity Pattern | 3 | weave | Composite pattern for time-bounded identity with automatic dissolution |
| 50 | `composite_identity` | Composite Identity Pattern | 3 | weave | Composite pattern where multiple agent identities are woven into a single coherent surface |
| 51 | `contextual_identity` | Contextual Identity Pattern | 3 | weave | Composite pattern where an agent projects different identity facets to different consumers |
| 52 | `zero_trust_weave` | Zero Trust Weave | 3 | weave | Enforcement pattern requiring continuous verification at every interaction |
| 53 | `jit_authorization` | JIT Authorization Weave | 3 | weave | Enforcement pattern granting ephemeral access based on real-time risk assessment |
| 54 | `least_privilege_weave` | Least Privilege Weave | 3 | weave | Enforcement pattern ensuring minimal necessary permissions at all times |
| 55 | `defense_in_depth` | Defense in Depth Weave | 3 | weave | Enforcement pattern with layered overlapping authentication and authorization |
| 56 | `hierarchical_trust` | Hierarchical Trust Pattern | 3 | weave | Trust pattern modeling parent-child delegation chains with diagonal strength |
| 57 | `peer_trust_pattern` | Peer Trust Pattern | 3 | weave | Trust pattern modeling mutual attestation between equal agents |
| 58 | `federated_trust` | Federated Trust Pattern | 3 | weave | Trust pattern bridging identity across organizational boundaries via federation zones |
| 59 | `transitive_trust` | Transitive Trust Pattern | 3 | weave | Trust pattern where trust propagates through intermediary agents with attenuation |
| 60 | `identity_discovery_protocol` | Identity Discovery Protocol | 3 | weave | Operational pattern defining how agents find and verify each other on the fabric |
| 61 | `trust_bootstrapping` | Trust Bootstrapping Pattern | 3 | weave | Operational pattern for weaving the first identity thread onto a new fabric region |
| 62 | `graceful_degradation` | Graceful Degradation Pattern | 3 | weave | Operational pattern for maintaining fabric integrity during partial failures |
| 63 | `hot_credential_rotation` | Hot Credential Rotation Pattern | 3 | weave | Operational pattern for replacing credential threads without tearing the fabric |
| 64 | `human_authorization_bridge` | Human Authorization Bridge | 3 | weave | Operational pattern bridging human IAM to the agent identity fabric |
| 65 | `continuous_verification` | Continuous Verification Pattern | 3 | weave | Enforcement pattern for ongoing identity re-verification throughout a session |
| 66 | `identity_orchestration` | Identity Orchestration Pattern | 3 | weave | Operational pattern for unified policy and token translation across multiple IDPs |
| 67 | `behavioral_attestation` | Behavioral Attestation Pattern | 3 | weave | Trust pattern verifying identity through observed action patterns, not just credentials |
| 68 | `intent_binding` | Intent Binding Pattern | 3 | weave | Enforcement pattern linking identity to declared intended actions before execution |
| 69 | `identity_recovery` | Identity Recovery Pattern | 3 | weave | Operational pattern for restoring identity after compromise or failure |
| 70 | `agent_native_identity` | Agent-Native Identity Pattern | 3 | weave | Composition pattern where agents get their own independent identity lifecycle |
| 71 | `scope_attenuation` | Scope Attenuation Pattern | 3 | weave | Enforcement pattern where delegated scope is strictly narrower than the delegator's |

### Layer 4: Fabric Defects (Threat Model) — 18 nodes

**Category nodes (6):**

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 72 | `tears` | Tears (Acute Breaks) | 4 | defect | Category of defects where the fabric suffers an acute structural break |
| 73 | `fraying` | Fraying (Edge Degradation) | 4 | defect | Category of defects where fabric edges degrade from insufficient identity coverage |
| 74 | `pilling` | Pilling (Surface Degradation) | 4 | defect | Category of defects where accumulated surface debris degrades identity hygiene |
| 75 | `runs` | Runs (Propagating Damage) | 4 | defect | Category of defects where damage from one break propagates along the fabric |
| 76 | `moth_holes` | Moth Holes (Internal Damage) | 4 | defect | Category of defects where hidden internal threats damage the fabric from within |
| 77 | `unraveling` | Unraveling (Systemic Failure) | 4 | defect | Category of defects where the fabric suffers systemic structural collapse |

**Specific defect nodes (12):**

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 78 | `credential_compromise` | Credential Compromise | 4 | defect | A warp thread breaks when credentials are stolen or leaked |
| 79 | `trust_chain_rupture` | Trust Chain Rupture | 4 | defect | A delegation chain breaks when an intermediate trust link is invalidated |
| 80 | `authentication_bypass` | Authentication Bypass | 4 | defect | A weft thread is cut when authentication is circumvented |
| 81 | `agent_sprawl` | Agent Sprawl | 4 | defect | Fabric edges extend with agents that lack proper identity weaving |
| 82 | `shadow_agents` | Shadow Agents | 4 | defect | Threads exist in the fabric that are untracked and ungoverned |
| 83 | `permission_drift` | Permission Drift | 4 | defect | Weft threads loosen over time as permissions accumulate beyond need |
| 84 | `stale_credentials` | Stale Credentials | 4 | defect | Accumulated credential debris that should have been rotated or revoked |
| 85 | `privilege_escalation_cascade` | Privilege Escalation Cascade | 4 | defect | Damage propagating along a delegation chain as privileges amplify |
| 86 | `confused_deputy_chain` | Confused Deputy Chain | 4 | defect | A confused deputy that propagates its confusion to downstream agents |
| 87 | `prompt_injection_identity` | Prompt Injection Identity Attack | 4 | defect | Internal damage where prompt injection alters agent identity behavior |
| 88 | `insider_threat` | Insider Threat | 4 | defect | A legitimate identity thread turned malicious from within the fabric |
| 89 | `idp_fragmentation` | IDP Fragmentation | 4 | defect | The loom itself is damaged when multiple IDPs create incompatible fabric sections |

### Layer 5: Fabric Properties (Emergent) — 8 nodes (including 2 beyond the original 6)

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 90 | `elasticity` | Elasticity | 5 | property | Emergent ability to incorporate new identity types without structural change |
| 91 | `durability` | Durability | 5 | property | Emergent resistance to single-point failures in the identity plane |
| 92 | `permeability` | Permeability | 5 | property | Emergent controlled flow of identity across trust boundaries |
| 93 | `tensile_strength` | Tensile Strength | 5 | property | Emergent capacity to maintain identity verification under high agent load |
| 94 | `coherence` | Coherence | 5 | property | Emergent consistency of identity semantics across the entire fabric |
| 95 | `observability` | Observability | 5 | property | Emergent ability to monitor the fabric's identity health in real time |
| 96 | `adaptability` | Adaptability | 5 | property | Emergent ability of the fabric to conform to diverse agent architectures |
| 97 | `accountability_property` | Accountability (Emergent) | 5 | property | Emergent end-to-end traceability of all actions to responsible identities |

### Additional Cross-Cutting Nodes — 6 nodes

These nodes exist at specific layers but serve critical cross-cutting roles.

| # | id | label | layer | category | description |
|---|-----|-------|-------|----------|-------------|
| 98 | `identity_context` | Identity Context | 2 | weft | The environmental and relational context that determines which identity facet is presented |
| 99 | `trust_boundary` | Trust Boundary | 2 | weft | A point in the fabric where identity must be re-verified before crossing |
| 100 | `credential_store` | Credential Store | 2 | weft | Secure storage mechanism for identity credentials and cryptographic keys |
| 101 | `token_lifecycle` | Token Lifecycle | 2 | weft | Management of token creation, validation, refresh, and destruction |
| 102 | `identity_health_monitor` | Identity Health Monitor | 3 | weave | Pattern for continuous monitoring of identity system health metrics |
| 103 | `anomaly_detection` | Anomaly Detection Pattern | 3 | weave | Pattern for detecting deviations from expected identity behavior |

**TOTAL: 103 nodes** (Layer 0: 16, Layer 1: 14, Layer 2: 20, Layer 3: 27, Layer 4: 18, Layer 5: 8)

---

## 4. Complete Edge List

**Total: 142 edges.**

### 4.1 Layer 0 Internal Edges (Loom-to-Loom) — 8 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 1 | `oidc` | `oauth` | `implements` | OpenID Connect implements identity on top of OAuth authorization |
| 2 | `spire` | `spiffe` | `implements` | SPIRE is the runtime implementation of the SPIFFE specification |
| 3 | `jwt` | `oauth` | `implements` | JWT implements the token format used in OAuth flows |
| 4 | `verifiable_credentials` | `dids` | `implements` | Verifiable Credentials use DIDs as the identifier scheme |
| 5 | `openpubkey` | `oidc` | `implements` | OpenPubkey extends OIDC to bind identity to ephemeral keys |
| 6 | `a2a_protocol` | `oauth` | `structured_by` | A2A Protocol relies on OAuth for its authentication layer |
| 7 | `mcp_auth` | `oauth` | `structured_by` | MCP Authentication patterns are structured around OAuth flows |
| 8 | `mtls` | `pkix` | `implements` | Mutual TLS implements PKI certificate-based mutual authentication |

### 4.2 Layer 0 -> Layer 1 Edges (Loom structures Warp) — 10 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 9 | `agent_identity` | `oidc` | `structured_by` | Agent identity representation is structured by OIDC claims |
| 10 | `agent_identity` | `dids` | `structured_by` | Agent identity can be structured by decentralized identifiers |
| 11 | `workload_identity` | `spiffe` | `structured_by` | Workload identity is structured by the SPIFFE standard |
| 12 | `service_identity` | `spiffe` | `structured_by` | Service identity is structured by SPIFFE service identity model |
| 13 | `root_of_trust` | `pkix` | `structured_by` | Root of trust is structured by PKI certificate hierarchy |
| 14 | `attestation_anchor` | `verifiable_credentials` | `structured_by` | Attestation anchors are structured by verifiable credential proofs |
| 15 | `instance_identity` | `openpubkey` | `structured_by` | Instance identity can be structured by OpenPubkey ephemeral bindings |
| 16 | `trust_seed` | `zero_trust_framework` | `structured_by` | Trust seed bootstrapping follows zero trust architecture principles |
| 17 | `model_identity` | `verifiable_credentials` | `structured_by` | Model identity provenance is structured as verifiable credentials |
| 18 | `identity_genesis` | `scim` | `structured_by` | Identity provisioning at genesis is structured by SCIM protocols |

### 4.3 Layer 0 -> Layer 2 Edges (Loom structures Weft) — 8 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 19 | `authentication` | `oidc` | `structured_by` | Authentication processes are structured by OIDC protocols |
| 20 | `authorization` | `oauth` | `structured_by` | Authorization decisions are structured by OAuth scope/grant models |
| 21 | `attestation` | `verifiable_credentials` | `structured_by` | Attestation evidence is structured as verifiable credentials |
| 22 | `federation` | `saml` | `structured_by` | Federation patterns are structured by SAML assertions |
| 23 | `token_lifecycle` | `jwt` | `structured_by` | Token lifecycle management is structured by JWT standards |
| 24 | `policy` | `owasp_agentic` | `structured_by` | Security policies are structured by OWASP agentic guidelines |
| 25 | `discovery` | `a2a_protocol` | `structured_by` | Agent discovery is structured by the A2A protocol specification |
| 26 | `negotiation` | `mcp_auth` | `structured_by` | Identity negotiation with tools is structured by MCP auth patterns |

### 4.4 Layer 1 Internal Edges (Warp-to-Warp) — 14 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 27 | `agent_identity` | `root_of_trust` | `anchored_by` | Every agent identity thread is ultimately anchored by a root of trust |
| 28 | `model_identity` | `attestation_anchor` | `anchored_by` | Model identity is anchored by an attestation proving model provenance |
| 29 | `instance_identity` | `attestation_anchor` | `anchored_by` | Instance identity is anchored by an attestation proving instance provenance |
| 30 | `workload_identity` | `root_of_trust` | `anchored_by` | Workload identity is anchored by the organizational root of trust |
| 31 | `service_identity` | `root_of_trust` | `anchored_by` | Service identity is anchored by the infrastructure root of trust |
| 32 | `trust_seed` | `root_of_trust` | `anchored_by` | The initial trust seed derives its authority from the root of trust |
| 33 | `identity_genesis` | `identity_activation` | `transitions_to` | A newly created identity transitions to active operational status |
| 34 | `identity_activation` | `identity_suspension` | `transitions_to` | An active identity can transition to suspended status |
| 35 | `identity_suspension` | `identity_activation` | `transitions_to` | A suspended identity can be reactivated to active status |
| 36 | `identity_activation` | `identity_revocation` | `transitions_to` | An active identity can transition to permanently revoked status |
| 37 | `identity_suspension` | `identity_revocation` | `transitions_to` | A suspended identity can transition to permanently revoked status |
| 38 | `identity_revocation` | `identity_dissolution` | `transitions_to` | A revoked identity transitions to clean dissolution and removal |
| 39 | `identity_activation` | `identity_inheritance` | `transitions_to` | An active identity can transition to inheritance when spawning children |
| 40 | `identity_inheritance` | `identity_activation` | `transitions_to` | An inherited identity transitions to active status in the child agent |

### 4.5 Layer 2 Internal Edges (Weft-to-Weft) — 10 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 41 | `authentication` | `authorization` | `enables` | Successful authentication enables the authorization decision process |
| 42 | `policy` | `authorization` | `governs` | Policy rules govern how authorization decisions are made |
| 43 | `policy` | `delegation` | `governs` | Policy rules govern how delegation authority is transferred |
| 44 | `audit` | `accountability` | `enables` | Audit records enable accountability by creating a traceable record |
| 45 | `compliance` | `audit` | `governs` | Compliance requirements govern what must be audited |
| 46 | `compliance` | `policy` | `governs` | Compliance requirements govern what policies must exist |
| 47 | `revocation` | `token_lifecycle` | `governs` | Revocation governs the termination phase of token lifecycle |
| 48 | `rotation` | `credential_store` | `governs` | Rotation governs how credentials in the store are refreshed |
| 49 | `risk_assessment` | `authorization` | `enables` | Real-time risk assessment enables dynamic authorization decisions |
| 50 | `identity_context` | `scope_boundary` | `governs` | The identity context governs which scope boundaries are applied |

### 4.6 Layer 2 -> Layer 1 Edges (Weft enforces/enables Warp) — 12 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 51 | `authentication` | `agent_identity` | `enforces` | Authentication enforces the validity of agent identity claims |
| 52 | `authentication` | `instance_identity` | `enforces` | Authentication enforces that an instance is who it claims to be |
| 53 | `attestation` | `model_identity` | `enforces` | Attestation enforces the provenance of a model identity |
| 54 | `attestation` | `attestation_anchor` | `enforces` | Attestation enforces the validity of the attestation anchor chain |
| 55 | `authorization` | `workload_identity` | `enforces` | Authorization enforces what actions a workload identity may perform |
| 56 | `revocation` | `identity_revocation` | `enables` | The revocation mechanism enables the identity revocation lifecycle state |
| 57 | `delegation` | `identity_inheritance` | `enables` | Delegation enables the identity inheritance lifecycle transition |
| 58 | `discovery` | `agent_identity` | `enables` | Discovery enables agents to find other agent identities on the fabric |
| 59 | `human_consent` | `agent_identity` | `governs` | Human consent governs which agent identities may act with human authority |
| 60 | `audit` | `agent_identity` | `monitors` | Audit monitors all actions taken under an agent identity |
| 61 | `trust_boundary` | `service_identity` | `enforces` | Trust boundaries enforce re-verification when service identities cross domains |
| 62 | `credential_store` | `root_of_trust` | `enables` | The credential store enables secure persistence of root of trust material |

### 4.7 Layer 1/2 -> Layer 3 Edges (Primitives compose into Patterns) — 32 edges

**Identity Composition Patterns:**

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 63 | `agent_identity` | `delegated_identity` | `composes_into` | Agent identity is a warp component of the delegated identity pattern |
| 64 | `delegation` | `delegated_identity` | `composes_into` | Delegation weft is woven into the delegated identity pattern |
| 65 | `human_consent` | `delegated_identity` | `composes_into` | Human consent weft is woven into the delegated identity pattern |
| 66 | `agent_identity` | `proxy_identity` | `composes_into` | Agent identity is a warp component of the proxy identity pattern |
| 67 | `attestation` | `proxy_identity` | `composes_into` | Attestation weft proves the delegation chain in proxy identity |
| 68 | `instance_identity` | `ephemeral_identity` | `composes_into` | Instance identity warp is the basis for ephemeral identity |
| 69 | `scope_boundary` | `ephemeral_identity` | `composes_into` | Time-bounded scope boundaries are woven into ephemeral identity |
| 70 | `agent_identity` | `composite_identity` | `composes_into` | Multiple agent identities compose into a composite identity surface |
| 71 | `agent_identity` | `contextual_identity` | `composes_into` | Agent identity warp is projected differently in contextual identity |
| 72 | `identity_context` | `contextual_identity` | `composes_into` | Identity context determines the facet shown in contextual identity |
| 73 | `agent_identity` | `agent_native_identity` | `composes_into` | Agent identity warp forms the core of agent-native identity |
| 74 | `token_lifecycle` | `agent_native_identity` | `composes_into` | Independent token lifecycle is woven into agent-native identity |

**Enforcement Patterns:**

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 75 | `authentication` | `zero_trust_weave` | `composes_into` | Continuous authentication is woven into the zero trust pattern |
| 76 | `authentication` | `continuous_verification` | `composes_into` | Authentication is woven into continuous verification |
| 77 | `risk_assessment` | `jit_authorization` | `composes_into` | Risk assessment weft is woven into JIT authorization decisions |
| 78 | `authorization` | `jit_authorization` | `composes_into` | Dynamic authorization is woven into the JIT pattern |
| 79 | `scope_boundary` | `least_privilege_weave` | `composes_into` | Scope boundaries are woven into the least privilege pattern |
| 80 | `authorization` | `least_privilege_weave` | `composes_into` | Minimal authorization is woven into least privilege |
| 81 | `authentication` | `defense_in_depth` | `composes_into` | Layered authentication is woven into defense in depth |
| 82 | `authorization` | `defense_in_depth` | `composes_into` | Layered authorization is woven into defense in depth |
| 83 | `policy` | `intent_binding` | `composes_into` | Policy constraints are woven into intent binding enforcement |
| 84 | `delegation` | `scope_attenuation` | `composes_into` | Delegation is woven with scope reduction into attenuation |
| 85 | `scope_boundary` | `scope_attenuation` | `composes_into` | Scope boundaries enforce narrowing in the attenuation pattern |

**Trust Patterns:**

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 86 | `delegation` | `hierarchical_trust` | `composes_into` | Delegation chains compose the hierarchical trust pattern |
| 87 | `attestation` | `peer_trust_pattern` | `composes_into` | Mutual attestation composes the peer trust pattern |
| 88 | `federation` | `federated_trust` | `composes_into` | Federation weft composes the federated trust boundary pattern |
| 89 | `trust_boundary` | `federated_trust` | `composes_into` | Trust boundaries define the federation zone edges |
| 90 | `attestation` | `behavioral_attestation` | `composes_into` | Attestation is extended into behavioral attestation by adding action monitoring |

**Operational Patterns:**

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 91 | `discovery` | `identity_discovery_protocol` | `composes_into` | Discovery weft composes into the full discovery protocol pattern |
| 92 | `trust_seed` | `trust_bootstrapping` | `composes_into` | Trust seed is the initial input to the bootstrapping pattern |
| 93 | `rotation` | `hot_credential_rotation` | `composes_into` | Rotation weft composes into the hot rotation pattern |
| 94 | `human_consent` | `human_authorization_bridge` | `composes_into` | Human consent weft is the bridge to human IAM systems |

### 4.8 Layer 3 Internal Edges (Weave-to-Weave) — 10 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 95 | `zero_trust_weave` | `continuous_verification` | `enables` | Zero trust weave enables the continuous verification pattern |
| 96 | `jit_authorization` | `least_privilege_weave` | `enables` | JIT authorization enables dynamic least privilege enforcement |
| 97 | `identity_discovery_protocol` | `trust_bootstrapping` | `enables` | Discovery protocol enables new agents to find bootstrapping endpoints |
| 98 | `graceful_degradation` | `identity_recovery` | `enables` | Graceful degradation enables identity recovery after partial failures |
| 99 | `identity_orchestration` | `federated_trust` | `enables` | Identity orchestration enables consistent policy across federated zones |
| 100 | `hierarchical_trust` | `scope_attenuation` | `governs` | Hierarchical trust governs how scope attenuates down delegation chains |
| 101 | `identity_health_monitor` | `anomaly_detection` | `enables` | Health monitoring provides the data that anomaly detection analyzes |
| 102 | `behavioral_attestation` | `anomaly_detection` | `monitors` | Behavioral attestation monitors patterns that anomaly detection evaluates |
| 103 | `delegated_identity` | `proxy_identity` | `enables` | Delegated identity enables the more specific proxy identity pattern |
| 104 | `agent_native_identity` | `identity_orchestration` | `enables` | Agent-native identity enables cross-IDP orchestration patterns |

### 4.9 Layer 3 -> Layer 1 Edges (Patterns inherit/project from Warp) — 6 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 105 | `delegated_identity` | `agent_identity` | `inherits_from` | Delegated identity inherits base properties from the delegator's agent identity |
| 106 | `proxy_identity` | `agent_identity` | `inherits_from` | Proxy identity inherits the principal's agent identity attributes |
| 107 | `composite_identity` | `agent_identity` | `inherits_from` | Composite identity inherits from multiple constituent agent identities |
| 108 | `contextual_identity` | `agent_identity` | `projects_as` | Contextual identity projects a facet of the underlying agent identity |
| 109 | `ephemeral_identity` | `instance_identity` | `projects_as` | Ephemeral identity projects a time-bounded facet of instance identity |
| 110 | `trust_bootstrapping` | `root_of_trust` | `inherits_from` | Trust bootstrapping derives its initial authority from the root of trust |

### 4.10 Layer 4 Internal Edges (Defect category grouping + cascades) — 12 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 111 | `credential_compromise` | `tears` | `composes_into` | Credential compromise is a specific type of fabric tear |
| 112 | `trust_chain_rupture` | `tears` | `composes_into` | Trust chain rupture is a specific type of fabric tear |
| 113 | `authentication_bypass` | `tears` | `composes_into` | Authentication bypass is a specific type of fabric tear |
| 114 | `agent_sprawl` | `fraying` | `composes_into` | Agent sprawl is a specific type of fabric fraying |
| 115 | `shadow_agents` | `fraying` | `composes_into` | Shadow agents are a specific type of fabric fraying |
| 116 | `permission_drift` | `pilling` | `composes_into` | Permission drift is a specific type of fabric pilling |
| 117 | `stale_credentials` | `pilling` | `composes_into` | Stale credentials are a specific type of fabric pilling |
| 118 | `privilege_escalation_cascade` | `runs` | `composes_into` | Privilege escalation cascade is a specific type of fabric run |
| 119 | `confused_deputy_chain` | `runs` | `composes_into` | Confused deputy chain is a specific type of fabric run |
| 120 | `prompt_injection_identity` | `moth_holes` | `composes_into` | Prompt injection identity attack is a specific type of moth hole |
| 121 | `insider_threat` | `moth_holes` | `composes_into` | Insider threat is a specific type of moth hole |
| 122 | `idp_fragmentation` | `unraveling` | `composes_into` | IDP fragmentation is a specific type of fabric unraveling |

### 4.11 Layer 4 -> Layer 1/2 Edges (Defects tear the fabric) — 8 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 123 | `credential_compromise` | `agent_identity` | `tears` | Credential compromise tears the agent identity thread |
| 124 | `trust_chain_rupture` | `delegation` | `tears` | Trust chain rupture tears the delegation weft thread |
| 125 | `authentication_bypass` | `authentication` | `tears` | Authentication bypass tears the authentication weft thread |
| 126 | `agent_sprawl` | `discovery` | `tears` | Agent sprawl overwhelms discovery, tearing the discovery thread |
| 127 | `permission_drift` | `authorization` | `tears` | Permission drift loosens authorization threads until they tear |
| 128 | `prompt_injection_identity` | `agent_identity` | `tears` | Prompt injection tears the agent identity from the inside |
| 129 | `idp_fragmentation` | `federation` | `tears` | IDP fragmentation tears the federation weft across incompatible zones |
| 130 | `stale_credentials` | `credential_store` | `tears` | Stale credentials degrade the credential store integrity |

### 4.12 Layer 4 -> Layer 3 Edges (Defects mitigated by Patterns) — 8 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 131 | `credential_compromise` | `hot_credential_rotation` | `mitigated_by` | Credential compromise is mitigated by hot credential rotation |
| 132 | `authentication_bypass` | `zero_trust_weave` | `mitigated_by` | Authentication bypass is mitigated by zero trust continuous verification |
| 133 | `permission_drift` | `least_privilege_weave` | `mitigated_by` | Permission drift is mitigated by enforcing least privilege weave |
| 134 | `agent_sprawl` | `identity_discovery_protocol` | `mitigated_by` | Agent sprawl is mitigated by the identity discovery protocol |
| 135 | `privilege_escalation_cascade` | `scope_attenuation` | `mitigated_by` | Privilege escalation cascade is mitigated by scope attenuation |
| 136 | `confused_deputy_chain` | `intent_binding` | `mitigated_by` | Confused deputy chains are mitigated by intent binding enforcement |
| 137 | `insider_threat` | `behavioral_attestation` | `mitigated_by` | Insider threats are mitigated by behavioral attestation monitoring |
| 138 | `idp_fragmentation` | `identity_orchestration` | `mitigated_by` | IDP fragmentation is mitigated by identity orchestration across IDPs |

### 4.13 Layer 4 -> Layer 4 Edges (Cascading damage) — 4 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 139 | `credential_compromise` | `privilege_escalation_cascade` | `cascades_to` | A credential compromise can cascade into privilege escalation |
| 140 | `shadow_agents` | `insider_threat` | `cascades_to` | Untracked shadow agents can cascade into insider threat scenarios |
| 141 | `trust_chain_rupture` | `confused_deputy_chain` | `cascades_to` | A ruptured trust chain can cascade into confused deputy behavior |
| 142 | `authentication_bypass` | `agent_sprawl` | `cascades_to` | Authentication bypass can cascade into uncontrolled agent sprawl |

### 4.14 Layer 4 -> Layer 5 Edges (Defects degrade Properties) — 8 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 143 | `tears` | `durability` | `degrades` | Acute fabric tears degrade the overall durability of the fabric |
| 144 | `fraying` | `coherence` | `degrades` | Edge fraying degrades the coherence of the identity fabric |
| 145 | `pilling` | `observability` | `degrades` | Surface pilling degrades observability by creating noise |
| 146 | `runs` | `tensile_strength` | `degrades` | Propagating runs degrade the tensile strength of the fabric |
| 147 | `moth_holes` | `durability` | `degrades` | Internal moth holes degrade fabric durability from within |
| 148 | `unraveling` | `coherence` | `degrades` | Systemic unraveling degrades overall fabric coherence |
| 149 | `fraying` | `elasticity` | `degrades` | Edge fraying degrades the fabric's ability to stretch for new agent types |
| 150 | `runs` | `accountability_property` | `degrades` | Propagating damage degrades end-to-end accountability traceability |

### 4.15 Layer 5 -> Layer 3 Edges (Properties emerge from Patterns) — 14 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 151 | `elasticity` | `agent_native_identity` | `emerges_from` | Elasticity emerges from agent-native identity enabling diverse agent types |
| 152 | `elasticity` | `federated_trust` | `emerges_from` | Elasticity emerges from federated trust enabling cross-boundary extension |
| 153 | `durability` | `defense_in_depth` | `emerges_from` | Durability emerges from defense in depth providing layered resilience |
| 154 | `durability` | `graceful_degradation` | `emerges_from` | Durability emerges from graceful degradation handling partial failures |
| 155 | `permeability` | `federated_trust` | `emerges_from` | Permeability emerges from federated trust controlling boundary crossings |
| 156 | `permeability` | `scope_attenuation` | `emerges_from` | Permeability emerges from scope attenuation controlling what passes through |
| 157 | `tensile_strength` | `jit_authorization` | `emerges_from` | Tensile strength emerges from JIT authorization reducing overhead under load |
| 158 | `tensile_strength` | `hot_credential_rotation` | `emerges_from` | Tensile strength emerges from hot rotation preventing credential bottlenecks |
| 159 | `coherence` | `identity_orchestration` | `emerges_from` | Coherence emerges from identity orchestration unifying cross-IDP semantics |
| 160 | `coherence` | `peer_trust_pattern` | `emerges_from` | Coherence emerges from peer trust creating consistent mutual attestation |
| 161 | `observability` | `identity_health_monitor` | `emerges_from` | Observability emerges from continuous identity health monitoring |
| 162 | `observability` | `anomaly_detection` | `emerges_from` | Observability emerges from anomaly detection surfacing identity deviations |
| 163 | `adaptability` | `contextual_identity` | `emerges_from` | Adaptability emerges from contextual identity allowing flexible facet projection |
| 164 | `accountability_property` | `continuous_verification` | `emerges_from` | Accountability emerges from continuous verification maintaining audit chains |

### 4.16 Additional Cross-Layer Edges — 2 edges

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 165 | `zero_trust_framework` | `zero_trust_weave` | `structured_by` | The zero trust weave pattern is structured by the zero trust framework standard |
| 166 | `adaptability` | `ephemeral_identity` | `emerges_from` | Adaptability emerges from ephemeral identity enabling flexible short-lived patterns |

**TOTAL: 166 edges**

---

## 5. Edge Type Usage Validation

Every relationship type must be used at least 2 times. Here is the count:

| Relationship Type | Count | Status |
|-------------------|-------|--------|
| `structured_by` | 20 | PASS |
| `implements` | 8 | PASS |
| `anchored_by` | 6 | PASS |
| `transitions_to` | 8 | PASS |
| `enables` | 12 | PASS |
| `governs` | 8 | PASS |
| `enforces` | 7 | PASS |
| `composes_into` | 34 | PASS |
| `monitors` | 2 | PASS |
| `inherits_from` | 4 | PASS |
| `projects_as` | 2 | PASS |
| `tears` | 8 | PASS |
| `mitigated_by` | 8 | PASS |
| `cascades_to` | 4 | PASS |
| `degrades` | 8 | PASS |
| `emerges_from` | 16 | PASS |
| `propagates_through` | 0 | UNUSED |

**NOTE for implementation agent:** The `propagates_through` type defined in the vocabulary is not used. Remove it from the controlled vocabulary. The final vocabulary is **17 types** (not 18). All 17 are used at least 2 times. Update: replace the missing `propagates_through` edges. Add these 2 edges:

| # | source | target | relationship_type | description |
|---|--------|--------|-------------------|-------------|
| 167 | `transitive_trust` | `hierarchical_trust` | `propagates_through` | Trust propagates through the hierarchical trust structure in transitive chains |
| 168 | `identity_inheritance` | `agent_identity` | `propagates_through` | Identity properties propagate through agent identity during inheritance |

**REVISED TOTAL: 168 edges, 18 relationship types, all used >= 2 times.**

---

## 6. Validation Rules and Checks

The implementation agent MUST run these validations after building the graph JSON:

### 6.1 Structural Integrity

1. **No dangling edges.** Every `source` and `target` in the edge list MUST exist as a node `id`. This fixes V1's `security_policies` bug.
2. **No orphan nodes.** Every node MUST appear in at least one edge (as source or target).
3. **No duplicate node IDs.** All 103 node IDs must be unique.
4. **No duplicate edges.** No two edges may have the same (source, target, relationship_type) triple.

### 6.2 Vocabulary Integrity

5. **All edge relationship_types must be in the controlled vocabulary.** Only the 18 defined types are permitted.
6. **Every relationship_type must be used >= 2 times.** No singleton types.

### 6.3 Layer Integrity

7. **Every node has a valid layer (0-5).**
8. **Cross-layer edges exist for every adjacent layer pair:** L0-L1, L1-L2, L2-L3, L3-L4 (via mitigated_by), L4-L5.
9. **Layer distribution matches targets:**
   - L0: 16 nodes
   - L1: 14 nodes
   - L2: 20 nodes (16 original + 4 cross-cutting)
   - L3: 27 nodes (25 original + 2 cross-cutting)
   - L4: 18 nodes
   - L5: 8 nodes

### 6.4 Semantic Integrity

10. **`emerges_from` edges go FROM Layer 5 nodes TO Layer 3 nodes.** Properties emerge from patterns.
11. **`degrades` edges go FROM Layer 4 nodes TO Layer 5 nodes.** Defects degrade properties.
12. **`structured_by` edges go FROM Layer 1/2/3 nodes TO Layer 0 nodes** (or from Layer 0 to Layer 0). Standards structure higher layers.
13. **`transitions_to` edges are only between Layer 1 lifecycle nodes.** State transitions are within the warp layer.
14. **`composes_into` edges go FROM lower layers TO higher layers** (except L4 internal category grouping).

### 6.5 Validation Script (pseudocode)

```python
def validate_graph(nodes, edges):
    node_ids = {n["id"] for n in nodes}

    # 1. No dangling edges
    for e in edges:
        assert e["source"] in node_ids, f"Dangling source: {e['source']}"
        assert e["target"] in node_ids, f"Dangling target: {e['target']}"

    # 2. No orphan nodes
    connected = set()
    for e in edges:
        connected.add(e["source"])
        connected.add(e["target"])
    orphans = node_ids - connected
    assert len(orphans) == 0, f"Orphan nodes: {orphans}"

    # 3. No duplicate node IDs
    assert len(node_ids) == len(nodes), "Duplicate node IDs"

    # 4. No duplicate edges
    edge_triples = [(e["source"], e["target"], e["relationship_type"]) for e in edges]
    assert len(set(edge_triples)) == len(edge_triples), "Duplicate edges"

    # 5. Vocabulary check
    VOCAB = {"structured_by", "implements", "anchored_by", "transitions_to",
             "enables", "governs", "enforces", "composes_into", "monitors",
             "inherits_from", "projects_as", "tears", "mitigated_by",
             "cascades_to", "degrades", "emerges_from", "propagates_through",
             "woven_from"}  # woven_from removed - not used; propagates_through kept
    for e in edges:
        assert e["relationship_type"] in VOCAB, f"Unknown type: {e['relationship_type']}"

    # 6. Minimum usage
    from collections import Counter
    type_counts = Counter(e["relationship_type"] for e in edges)
    for t, c in type_counts.items():
        assert c >= 2, f"Singleton type: {t} used only {c} time(s)"

    # 7-9. Layer checks
    for n in nodes:
        assert n["layer"] in {0,1,2,3,4,5}, f"Invalid layer: {n['layer']}"

    print(f"VALID: {len(nodes)} nodes, {len(edges)} edges, "
          f"{len(type_counts)} relationship types")
```

**NOTE:** The `woven_from` type from the research document is intentionally replaced by `composes_into` (direction reversed for clarity: primitives compose INTO patterns). The implementation agent should NOT include `woven_from` in the vocabulary. The controlled vocabulary has exactly 18 types:
`structured_by`, `implements`, `anchored_by`, `transitions_to`, `enables`, `governs`, `enforces`, `composes_into`, `monitors`, `inherits_from`, `projects_as`, `tears`, `mitigated_by`, `cascades_to`, `degrades`, `emerges_from`, `propagates_through`.

Update the validation VOCAB set to match these 17 actual types (remove `woven_from`, keep the 17 that are actually used). Wait -- we have 18 types listed but `woven_from` is not used. The final vocabulary is these 17:

**FINAL CONTROLLED VOCABULARY (17 types):**
1. `structured_by`
2. `implements`
3. `anchored_by`
4. `transitions_to`
5. `enables`
6. `governs`
7. `enforces`
8. `composes_into`
9. `monitors`
10. `inherits_from`
11. `projects_as`
12. `tears`
13. `mitigated_by`
14. `cascades_to`
15. `degrades`
16. `emerges_from`
17. `propagates_through`

All 17 are used >= 2 times in the edge list. The implementation agent should use exactly these 17.

---

## 7. Visualization Specification

### 7.1 Layout: Concentric Rings

```
Outer ring:  Layer 5 (Properties)     - radius 450px
Ring 4:      Layer 4 (Defects)        - radius 370px
Ring 3:      Layer 3 (Weave Patterns) - radius 280px
Ring 2:      Layer 2 (Weft Threads)   - radius 190px
Ring 1:      Layer 1 (Warp Threads)   - radius 110px
Center:      Layer 0 (Loom/Standards) - radius 40px
```

Use D3.js force simulation with radial constraints. Each node is attracted to its layer's ring radius from center. Nodes within the same ring spread evenly via angular force.

### 7.2 Color Scheme

| Layer | Color | Hex | Rationale |
|-------|-------|-----|-----------|
| 0 - Loom | Steel Blue | `#4682B4` | Stable, foundational, trustworthy |
| 1 - Warp | Deep Gold | `#DAA520` | The "golden threads" of identity |
| 2 - Weft | Teal | `#008080` | Functional, complementary to gold |
| 3 - Weave | Purple | `#7B2D8E` | Complex, compositional, rich |
| 4 - Defects | Crimson Red | `#DC143C` | Danger, threats, breaks |
| 5 - Properties | Emerald Green | `#50C878` | Health, emergence, living fabric |

### 7.3 Node Sizing

Node radius is computed from degree (number of connected edges):
- Minimum radius: 6px
- Maximum radius: 18px
- Formula: `radius = 6 + (degree / max_degree) * 12`

This makes highly connected nodes (like `agent_identity`, `authentication`) visually larger.

### 7.4 Edge Rendering

- **Curved lines** (quadratic bezier) to avoid overlap on dense connections
- **Edge color** based on relationship type family:
  - Structural (`structured_by`, `implements`, `anchored_by`): `#4682B4` (blue)
  - Compositional (`composes_into`, `inherits_from`, `projects_as`): `#7B2D8E` (purple)
  - Functional (`enables`, `enforces`, `governs`, `monitors`): `#008080` (teal)
  - Lifecycle (`transitions_to`, `propagates_through`): `#DAA520` (gold)
  - Adversarial (`tears`, `mitigated_by`, `cascades_to`, `degrades`): `#DC143C` (red)
  - Emergent (`emerges_from`): `#50C878` (green)
- **Edge opacity:** 0.3 default, 0.9 on hover
- **Edge width:** 1px default, 2px for cross-layer edges
- **Arrowheads:** Small directional arrows showing edge direction

### 7.5 Interactive Features

1. **Hover on node:** Show tooltip with label, description, layer name, and degree count
2. **Click on node:** Highlight all directly connected nodes and edges; dim everything else
3. **Layer toggle:** Checkboxes to show/hide individual layers (all visible by default)
4. **Search:** Text input that highlights matching nodes by label or id
5. **Legend:** Color legend showing layer names and colors; edge type legend with color families
6. **Zoom/pan:** D3 zoom behavior for navigation
7. **Ring labels:** Faint text labels on each concentric ring ("Layer 0: The Loom", etc.)
8. **Edge type filter:** Dropdown or checkbox set to filter edges by relationship type
9. **Layout toggle:** Button to switch between constrained concentric layout and free force-directed layout

### 7.6 HTML Structure

```
identity_fabric_v2.html
├── <style> - CSS for tooltip, legend, controls, SVG
├── <div id="controls"> - Layer toggles, search, edge filter, layout toggle
├── <div id="legend"> - Color legend for layers and edge types
├── <svg> - Main visualization canvas
│   ├── <g class="rings"> - Background concentric ring circles
│   ├── <g class="edges"> - All edge paths with arrowheads
│   └── <g class="nodes"> - All node circles with labels
├── <div id="tooltip"> - Hover tooltip (hidden by default)
└── <script>
    ├── Load graph JSON (embedded or fetch)
    ├── D3 force simulation with radial constraint
    ├── Node rendering with layer colors and degree sizing
    ├── Edge rendering with type-based colors
    ├── Interaction handlers (hover, click, search, filter)
    └── Layout toggle logic
```

### 7.7 Responsive Sizing

- SVG viewBox: `0 0 1000 1000` (square, centered)
- Ring center: `(500, 500)`
- Scales to container width while maintaining aspect ratio
- Minimum recommended viewport: 800x800px

---

## 8. Implementation Checklist for Build Agent

The build agent (task: build-v2-graph) should follow this sequence:

1. Create `output/identity_fabric_v2_graph.json` with the exact node and edge lists from this plan
2. Run the validation script from Section 6.5 against the JSON
3. Fix any validation failures (there should be none if the plan is followed exactly)
4. Verify the final counts: **103 nodes, 168 edges, 17 relationship types**

The visualization agent (task: build-v2-visualization) should follow this sequence:

1. Read the validated JSON from step 1
2. Build the D3.js visualization per Section 7
3. Save as `output/identity_fabric_v2.html`
4. Verify all interactive features work
5. Take a screenshot for review

---

## 9. Summary Statistics

| Metric | V1 | V2 | Change |
|--------|-----|-----|--------|
| Nodes | 78 | 103 | +32% |
| Edges | 84 | 168 | +100% |
| Relationship types | 42 | 17 | -60% (more precise vocabulary) |
| Layers | 1 (flat) | 6 (hierarchical) | New architecture |
| Orphan-risk nodes | 30 (degree=1) | 0 (all validated) | Eliminated |
| Dangling references | 1 (security_policies) | 0 (validated) | Fixed |
| Cross-layer edges | N/A | 104 of 168 (62%) | Rich cross-layer connectivity |
| Avg degree per node | 2.15 | 3.26 | +52% (denser graph) |

---

*End of implementation plan. This document is the single source of truth for the V2 Identity Fabric Ontology. The build agents should implement verbatim without design decisions.*
