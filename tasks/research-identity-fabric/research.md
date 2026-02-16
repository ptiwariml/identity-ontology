# Identity Fabric Ontology V2 - Research Document

**NIRVANA++ Research Phase**
**Date:** 2026-02-15
**Author:** NIRVANA++ Research Agent
**Input:** V1 ontology_graph.json (78 nodes, 84 edges), crowd_speak.txt, user insight on "identity fabric"

---

## 1. V1 Gap Analysis

### 1.1 What V1 Does Well

The V1 ontology is a competent **flat taxonomy** of identity concepts in agentic systems. Specific strengths:

- **Comprehensive category coverage.** Five categories (identity: 18 nodes, enforcement: 21, relationship: 14, threat: 12, standard: 13) touch all major areas of the problem space.
- **Rich identity type taxonomy.** The identity category distinguishes 18 types including agent, model, instance, delegated, proxy, ephemeral, persistent, session-scoped, task-scoped, code agent, tool agent, orchestrator, validator, human-authorized, composite, multi-agent, workload, and service identities. This is genuinely thorough.
- **Threat modeling included.** 12 threat nodes with edges connecting to the identity and enforcement concepts they target (e.g., confused_deputy -> delegated_identity via "exploits", impersonation -> agent_identity via "threatens").
- **Standards mapping.** The V1 links real-world standards (OAuth, OIDC, SPIFFE/SPIRE, VCs, DIDs, MCP auth, OWASP, Zero Trust, JWT, SAML, PKIX, mTLS) to the concepts they implement, enable, or standardize.
- **Edge diversity.** 42 unique relationship types across 84 edges. This captures nuance (e.g., distinguishing "mitigates" from "prevents" from "addresses").

### 1.2 What V1 Misses

Despite taxonomic completeness, V1 has fundamental architectural problems:

**1.2.1 It's flat, not layered.**
All 78 nodes exist at the same level of abstraction. There is no distinction between foundational primitives and emergent properties. `agent_identity` (a core primitive) sits at the same level as `audit_trails` (an enforcement mechanism) and `federation` (a relationship pattern). There is no concept of layers, substrates, or hierarchy of abstraction.

**1.2.2 Identity is treated as a feature, not a substrate.**
The V1 treats identity as one of many concerns an agentic system has, alongside enforcement, relationships, etc. The edges tell you "agent_identity requires authentication" but they do not tell you that authentication *exists because of* and *on top of* identity. There is no directionality of dependency — no sense that identity is the foundation everything else is built upon.

**1.2.3 No compositional model.**
V1 has `composite_identity` and `multi_agent_identity` as nodes, but there is no mechanism for describing *how* identities compose. How does an orchestrator's identity relate to the identities of the agents it coordinates? How does delegated identity inherit, attenuate, or transform the delegator's identity? The V1 says "composite_identity enables multi_agent_identity" but not *how*.

**1.2.4 No lifecycle/state model.**
Identity in agentic systems is not static. Agents spawn, evolve, delegate, merge, split, and terminate. The V1 has `ephemeral_identity` and `persistent_identity` as types but no concept of identity *state transitions* — how an identity moves from creation through active use to revocation or inheritance.

**1.2.5 No context-sensitivity.**
The V1 does not model how identity changes based on context. The same agent may present different identity facets depending on whether it is talking to a peer, a tool, a human, or crossing a trust boundary. There is no concept of identity projection or contextual identity selection.

**1.2.6 Missing operational concepts.**
Absent from V1:
- Identity discovery (how agents find and verify each other)
- Identity negotiation (how identity is established in novel interactions)
- Identity inheritance (what happens to identity when agents fork/spawn)
- Behavioral identity / behavioral attestation (identity through action patterns, not just credentials)
- Intent binding (linking identity to intended actions, not just permissions)
- Recovery patterns (what happens when identity is compromised)
- Identity observability (runtime monitoring of identity health)

### 1.3 Structural Issues

Quantitative analysis reveals specific structural problems:

- **Dangling edge reference.** `owasp_agentic` has an edge targeting `security_policies` which does not exist as a node. This is a data integrity bug.
- **30 leaf nodes (degree = 1).** Nearly 40% of all nodes connect to exactly one other node. This indicates a "star" or "spoke" topology rather than a richly interconnected graph. Many nodes are taxonomic endpoints rather than integrated concepts.
- **Weak cross-category connectivity.** Only 40 of 84 edges (48%) cross category boundaries. The identity->relationship category pair has only 1 edge. The relationship->identity pair has 0 edges. This means the "relationship" category is largely disconnected from the "identity" category it should be deeply entangled with.
- **Hub dependency.** `authentication` (degree 9), `authorization` (7), and `agent_identity` (7) are extreme hubs. Remove any of these and large portions of the graph disconnect. The V1 lacks structural resilience — there are no alternative paths between concepts.
- **No identity->threat edges.** While threats threaten identity (6 edges from threat to identity), identity itself has no defensive or proactive edges toward threats. Identity is purely passive in the V1.

#EXPORT_CRITICAL: V1 is a solid taxonomy but a poor architecture. It catalogs WHAT exists but not HOW things compose, layer, or depend on each other. V2 must be an architectural model, not a catalog.

---

## 2. Crowd Insights Synthesis

### 2.1 Pain Points Extracted

From the crowd_speak.txt and broader industry signals, the core pain points cluster into four areas:

**Accountability Gap:**
> "If an agent doesn't have a real identity, you can't reason about what it's allowed to do, what it touches, or who's accountable when something breaks."

The fundamental problem: agents without durable identity are anonymous automation. When something breaks, there is no chain of accountability. Compliance teams cannot answer "which agent accessed what, when, and under whose authority?"

**Shared Credential Anti-Pattern:**
> "Enterprises are treating AI agents like users with API keys. They're not."

Agents are being shoehorned into human IAM systems. They authenticate via shared credentials, inherit human user permissions, and lack independent identity. This creates:
- Over-privileged access (agents inherit full user scopes)
- Weak audit trails (actions attributed to the human, not the agent)
- No revocation granularity (revoking the human credential kills all their agents)

**Agent Sprawl:**
> "Security orgs discover agent sprawl only during post-incident forensics."

Agents proliferate without governance. Nobody knows how many agents exist, what they can access, or who authorized them. This is the agent equivalent of shadow IT, but worse because agents can act autonomously and continuously ("agents don't sleep, don't log off").

**IDP Fragmentation:**
> "Agents authenticate across multiple IDPs (Okta, Entra, Ping) with no unified view."

Enterprise identity infrastructure was built for humans. Agents must navigate multiple identity providers with no unified identity plane. Each IDP has its own token formats, lifecycle policies, and trust models.

### 2.2 Emerging Patterns

**Just-in-Time (JIT) Authorization:**
Rather than pre-provisioned static permissions, grant agent access dynamically based on real-time risk assessment and context. Permissions are ephemeral — granted at the moment of need and revoked immediately after.

**Zero Trust for Agents:**
Never trust, always verify. Every agent interaction (agent-to-agent, agent-to-tool, agent-to-data) requires fresh verification. No implicit trust based on network position or prior authentication.

**Identity Orchestration:**
The need for a layer that sits *above* existing IDPs and provides unified policy, token translation, and continuous monitoring. This is not replacing Okta/Entra/Ping but orchestrating across them.

**Agent-Native Identity:**
Treating agents as first-class identity citizens, not user-proxies. Agents get their own credentials, their own lifecycle, their own audit trails. The identity is native to the agent, not borrowed from a human.

**Continuous Monitoring:**
Authentication is not a one-time gate but a continuous process. Agent behavior is monitored for drift from expected patterns. Identity confidence decays over time and must be refreshed.

### 2.3 Commercial Approaches

**Strata.io / Maverics:**
The most articulate commercial framing: Maverics as a "neutral policy fabric" that sits above existing IDPs. Key concepts:
- Agent-native identity (first-class agent authentication and authorization)
- JIT access based on real-time risk and context
- Zero app rewrites (works with legacy stack, multi-cloud, hybrid)
- Audit-ready from day one (complete provenance)

Strata's language of "neutral policy fabric" is significant. It positions identity not as a property of the agent or the system but as a *fabric* that spans the entire environment.

**Industry Trust Layer:**
Discussion of an "agentic trust layer" combining policy, identity, and risk. Agents that autonomously provision resources, transact, and pay need a trust substrate.

### 2.4 The Gap Nobody Is Filling

#EXPORT_CRITICAL: Everyone is bolting identity ONTO agents. Nobody is making identity the FOUNDATION.

The crowd discourse reveals a consistent pattern: identity is treated as a *feature to add* to agentic systems. Even the most sophisticated approaches (Strata/Maverics) frame identity as a *layer above* the agent infrastructure. The question being asked is: "How do we give agents identity?"

The question that should be asked is: **"How do we make identity the substrate on which agents exist?"**

The difference is architectural. In the current framing, you build an agent, then bolt on identity. In the fabric framing, identity is the medium through which agents manifest. An agent without identity doesn't lack a *feature* — it doesn't *exist* in the fabric.

This gap is the opportunity for V2.

---

## 3. Identity Fabric Concept Development

### 3.1 Core Thesis: Fabric = Substrate, Not Layer

Praveen's insight:
> "The identity management for agentic systems to me is like having an identity fabric on which agents/tools roll."

This is a paradigm shift. The metaphor is not "identity as a service" or "identity as a layer" but **identity as a fabric** — the material substrate on which everything else exists and moves.

Consider the analogy to network fabric. In modern data center architecture, the network fabric is not a feature of the servers — it is the substrate that makes compute possible. Servers do not "have" network connectivity; they *exist within* the network fabric. You do not bolt networking onto servers; servers manifest *on* the network.

The identity fabric is the same concept applied to agentic systems. Agents do not "have" identity; they *exist on* the identity fabric. Without the fabric, there is nothing for agents to exist on. Identity is not a property of agents — agents are a manifestation of identity.

### 3.2 The Fabric Metaphor — Structural Elements

The textile fabric metaphor provides a remarkably precise vocabulary for the V2 ontology:

**Warp Threads (Vertical/Structural):**
The warp threads are the long, fixed threads that form the skeleton of the fabric. They run the full length and provide structural integrity. In the identity fabric:
- Core identity primitives (agent identity, model identity, instance identity)
- Persistent trust relationships
- Root credentials and attestation chains
- The "bones" of the system — the things that must exist before anything else can be woven

**Weft Threads (Horizontal/Functional):**
The weft threads are woven through the warp, creating the actual fabric surface. They can vary in material, color, and density. In the identity fabric:
- Enforcement mechanisms (authentication, authorization, policy)
- Governance patterns (audit, compliance, accountability)
- Operational behaviors (delegation, federation, discovery)
- The "muscles" of the system — the functional patterns that create utility

**The Weave Pattern:**
How warp and weft interlock determines the fabric's properties. Different weave patterns create different fabrics with different characteristics:
- A tight weave (strict identity verification at every interaction) creates a strong, rigid fabric — high security but low flexibility
- A loose weave (trust-based, with periodic verification) creates a flexible, breathable fabric — more agile but more vulnerable
- A twill pattern (diagonal trust propagation) creates bias strength — good for hierarchical delegation chains
- A satin weave (long floats with minimal interlocking) creates a smooth surface — good for cross-boundary federation but with weaker internal cohesion

**Fabric Properties (Emergent):**
The properties of the fabric emerge from the weave, not from individual threads:
- **Elasticity** — the fabric can stretch to accommodate new agent types, new trust patterns, new standards without tearing. This is extensibility.
- **Durability** — the fabric survives attacks. Cut one thread (compromise one credential) and the fabric holds because other threads carry the load. This is resilience.
- **Permeability** — controlled boundary crossing. The fabric allows certain things through (authorized cross-domain agent actions) while blocking others (unauthorized escalation). This is governance.
- **Tensile strength** — how much stress the fabric can bear before failure. Under load (many agents, many interactions, complex delegation chains), does the identity system hold? This is scalability.
- **Drape** — how the fabric conforms to different shapes. Can the same identity fabric work for a simple tool-calling agent and a complex multi-agent orchestration? This is adaptability.

**Fabric Defects (Threats):**
- **Tears** — a broken trust chain or compromised credential creates a tear. The fabric's integrity is breached. Threats like impersonation and credential theft are tears.
- **Fraying** — edges of the fabric where identity coverage thins. Agent sprawl is fraying — agents at the edges with weak or no identity.
- **Pilling** — accumulated surface degradation. Stale credentials, orphaned sessions, permission drift — the slow degradation of identity hygiene.
- **Runs** — when one thread breaks and the damage propagates. A privilege escalation that cascades through delegation chains is a run.
- **Moth holes** — hidden damage from within. Prompt injection identity attacks, confused deputy attacks — damage that appears from inside the fabric.

**Standards as Looms:**
The loom is the framework that holds the warp threads and guides the weaving. Standards (OAuth, OIDC, SPIFFE, VCs, etc.) are the looms:
- They define the structure within which the fabric is woven
- They constrain what weave patterns are possible
- They provide the tools for creating the fabric
- You can use different looms (different standards stacks) to weave fabrics with different properties

### 3.3 How This Differs from Traditional IAM and Agentic IAM

**Traditional IAM (User-Centric):**
- Identity belongs to humans
- Authentication is a gate (pass/fail at entry)
- Authorization is role-based (static RBAC)
- Sessions are long-lived
- The model: identity is a *badge* you carry

**Current Agentic IAM (Agent-as-User):**
- Identity is borrowed from humans or modeled on human patterns
- Authentication is token-based (API keys, OAuth tokens)
- Authorization is scope-based (static scopes granted at token creation)
- Sessions vary but credentials are often long-lived
- The model: identity is a *feature* the agent has

**Identity Fabric (Agent-on-Substrate):**
- Identity is the medium agents exist within
- Authentication is continuous and contextual
- Authorization is woven into the fabric (emergent from the weave pattern)
- Identity is fluid — different facets in different contexts
- The model: identity is the *ground* agents stand on

#PATH_DECISION: The V2 ontology must model the fabric itself, not just the things that exist on the fabric. This means the ontology needs meta-concepts: concepts about how other concepts relate, compose, and emerge.

### 3.4 Identity Fabric Properties — Formal Definitions

For V2, each fabric property should be formally defined:

| Property | Definition | Measured By | Threatened By |
|----------|-----------|-------------|---------------|
| Elasticity | Ability to incorporate new identity types without structural change | Time to onboard novel agent type | Rigid schema, tight coupling |
| Durability | Resistance to single-point failures in the identity plane | Percentage of fabric operational after N thread breaks | Credential theft, key compromise |
| Permeability | Controlled flow across trust boundaries | False positive/negative rate at boundary crossings | Over-permissive policies, zero-day bypasses |
| Tensile Strength | Capacity under load (agents x interactions x complexity) | Max throughput before identity verification latency degrades | Agent sprawl, DDoS on identity services |
| Coherence | Consistency of identity semantics across the fabric | Cross-domain identity resolution accuracy | IDP fragmentation, schema drift |
| Observability | Ability to monitor the fabric's health in real time | Mean time to detect identity anomaly | Silent failures, side-channel leaks |

#PLAN_UNCERTAINTY: Should fabric properties be modeled as first-class nodes in the ontology, or as meta-attributes of the weave patterns? If they are nodes, we need edges to everything they affect. If they are meta-attributes, the ontology becomes a multi-level model (concepts + meta-concepts).

---

## 4. Novel Ontology Architecture for V2

### 4.1 Layered Fabric Architecture

V2 should be organized as a layered fabric with five strata. From bottom to top:

```
Layer 5: FABRIC PROPERTIES (Emergent)
         Elasticity, durability, permeability, tensile strength, coherence, observability
         These EMERGE from the weave — they are not configured directly

Layer 4: FABRIC DEFECTS (Threats)
         Tears, fraying, pilling, runs, moth holes
         Defects that degrade or destroy the fabric

Layer 3: WEAVE PATTERNS (Functional)
         How warp and weft interlock: enforcement, governance, operations
         The active, dynamic behaviors of the system

Layer 2: WEFT THREADS (Horizontal/Functional)
         Enforcement primitives, governance primitives, operational primitives
         These are woven THROUGH the warp

Layer 1: WARP THREADS (Vertical/Structural)
         Core identity primitives, root trust, attestation anchors
         The skeleton that everything else is built on

Layer 0: THE LOOM (Standards & Frameworks)
         OAuth, OIDC, SPIFFE, VCs, DIDs, MCP, OWASP, Zero Trust
         The tools and standards that enable fabric construction
```

### 4.2 Layer Details

#### Layer 0: The Loom (Standards & Frameworks)

The loom provides the structural framework for weaving. Standards define what is possible.

Nodes (carried from V1 with additions):
- OAuth, OIDC, SPIFFE/SPIRE, Verifiable Credentials, DIDs, MCP Auth, OWASP Agentic, Zero Trust, JWT, SAML, PKIX, mTLS
- **New:** A2A Protocol (Google's Agent-to-Agent), ACP (Agent Communication Protocol), SCIM (cross-domain identity provisioning), OpenPubkey (binding identity to ephemeral keys)

The loom does not change often. It is the stable foundation of standards that the fabric is woven on.

#### Layer 1: Warp Threads (Identity Primitives)

These are the structural threads that run the full length of the fabric. They are persistent, foundational, and must exist before anything can be woven.

**Core Identity Primitives (the individual threads):**
- Agent Identity (the fundamental "who")
- Model Identity (which model backbone)
- Instance Identity (which specific running instance)
- Workload Identity (computational workload binding)
- Service Identity (service-level identity for microservice agents)

**Identity Lifecycle States (how threads are created and maintained):**
- Identity Genesis (creation/minting of a new identity)
- Identity Activation (identity becomes operational)
- Identity Suspension (temporary deactivation)
- Identity Revocation (permanent deactivation)
- Identity Inheritance (identity transferred on spawn/fork)
- Identity Dissolution (clean teardown)

**Trust Anchors (the tensioning of warp threads):**
- Root of Trust (the ultimate trust anchor — hardware, organizational, or protocol-level)
- Attestation Anchor (cryptographic proof of identity provenance)
- Trust Seed (initial trust bootstrapped at identity genesis)

#PATH_DECISION: V1 treated all identity types (delegated, proxy, ephemeral, etc.) as peers. V2 should distinguish between PRIMITIVE identities (warp threads — agent, model, instance) and DERIVED identities (weft products — delegated, proxy, composite). Derived identities emerge from weaving primitives with patterns.

#### Layer 2: Weft Threads (Functional Primitives)

These threads are woven horizontally through the warp. They provide function and capability.

**Enforcement Primitives:**
- Authentication (verifying thread identity)
- Authorization (granting thread capabilities)
- Attestation (proving thread provenance)
- Policy (rules governing thread behavior)

**Governance Primitives:**
- Audit (recording thread interactions)
- Accountability (binding threads to responsible entities)
- Compliance (ensuring threads meet regulatory requirements)
- Consent (human authorization gates)

**Operational Primitives:**
- Discovery (finding threads in the fabric)
- Negotiation (establishing new thread connections)
- Delegation (transferring thread authority)
- Federation (connecting threads across fabric boundaries)
- Revocation (removing thread access)
- Rotation (refreshing thread credentials)

#### Layer 3: Weave Patterns (How Warp and Weft Interlock)

This is where V2 becomes truly novel. The weave patterns describe *how* the primitives compose to create functional identity structures.

**Identity Composition Patterns:**
- **Delegated Identity** = Agent Identity (warp) + Delegation (weft) + Human Consent (weft) interlocked in a specific pattern
- **Proxy Identity** = Agent Identity (warp) + Delegation (weft) + Attestation (weft) interlocked to prove the delegation chain
- **Ephemeral Identity** = Instance Identity (warp) + Time-Bounded Policy (weft) interlocked with automatic dissolution
- **Composite Identity** = Multiple Agent Identities (warp threads) + Orchestration (weft) interlocked into a coherent surface
- **Contextual Identity** = Agent Identity (warp) + Context Projection (weft) — different facets presented to different consumers

**Enforcement Patterns (weave tightness):**
- **Zero Trust Weave** = Continuous Authentication (weft) + Every-Interaction Verification — extremely tight weave, no gaps
- **JIT Authorization Weave** = Dynamic Authorization (weft) + Risk Assessment (weft) + Ephemeral Grants — weave tightens and loosens in real time
- **Least Privilege Weave** = Minimal Permissions (weft) + Scope Boundaries (weft) — thin, precise threads
- **Defense in Depth Weave** = Layered Authentication + Layered Authorization + Layered Monitoring — multiple overlapping weave layers

**Trust Patterns (weave geometry):**
- **Hierarchical Trust** = Parent-Child delegation chains — a twill weave pattern with diagonal strength
- **Peer Trust** = Mutual attestation between equals — a plain weave with equal tension in all directions
- **Federated Trust** = Cross-boundary identity bridging — a jacquard pattern with complex interlocking across domains
- **Transitive Trust** = Trust propagation through intermediaries — a long-float pattern with risk of runs

**Operational Patterns:**
- **Identity Discovery Protocol** = How agents find and verify each other on the fabric
- **Trust Bootstrapping** = How new agents are woven into an existing fabric
- **Graceful Degradation** = How the fabric handles partial failures
- **Hot Credential Rotation** = Replacing threads without tearing the fabric

#### Layer 4: Fabric Defects (Threat Model)

Threats are modeled as defects in the fabric rather than external attacks. This reframing is important: it means threats are structural weaknesses, not just external forces.

**Tears (Acute Breaks):**
- Credential Compromise (a warp thread breaks)
- Trust Chain Rupture (a delegation chain breaks)
- Authentication Bypass (a weft thread is cut)

**Fraying (Edge Degradation):**
- Agent Sprawl (fabric edges extend without proper weaving)
- Shadow Agents (threads that exist in the fabric but are not tracked)
- Permission Drift (weft threads loosen over time)

**Pilling (Surface Degradation):**
- Stale Credentials (accumulated surface debris)
- Orphaned Sessions (detached thread fragments)
- Audit Gaps (thin spots in the governance weave)

**Runs (Propagating Damage):**
- Privilege Escalation Cascade (damage propagating along a delegation chain)
- Trust Boundary Collapse (a boundary failure that cascades)
- Confused Deputy Chain (a confused deputy that confuses the next agent)

**Moth Holes (Internal Damage):**
- Prompt Injection Identity Attack (damage from within the thread itself)
- Insider Threat (a legitimate thread turned malicious)
- Side-Channel Identity Leakage (information bleeding through the weave)

**Unraveling (Systemic Failure):**
- IDP Fragmentation (the loom itself is damaged)
- Standards Conflict (incompatible looms creating incompatible fabric sections)
- Identity Plane Overload (the fabric tears under its own weight)

#PLAN_UNCERTAINTY: How granular should the threat model be? V1 had 12 threat nodes. The fabric defect model above has ~18 categories. Should each be a node, or should defect categories be higher-level groupings with specific threats as sub-nodes?

#### Layer 5: Fabric Properties (Emergent)

These properties are not configured directly — they *emerge* from the combination of warp threads, weft threads, and weave patterns.

- **Elasticity** emerges from: extensible identity primitives + loosely coupled weave patterns + standards-based looms
- **Durability** emerges from: redundant trust anchors + defense-in-depth weave + graceful degradation patterns
- **Permeability** emerges from: trust boundary weave patterns + federation patterns + policy enforcement weave
- **Tensile Strength** emerges from: efficient authentication primitives + distributed identity resolution + minimal latency patterns
- **Coherence** emerges from: consistent identity primitives + standardized weave patterns + shared looms
- **Observability** emerges from: audit weave patterns + identity health monitoring + anomaly detection patterns

These properties should be modeled as derived/computed attributes in the ontology, with edges tracing which lower-layer elements contribute to each property.

### 4.3 Edge Types in V2

V1 had 42 relationship types — far too many. Many were used only once. V2 should use a controlled vocabulary:

**Structural Edges (how the fabric is built):**
- `woven_from` — a higher-layer concept is woven from lower-layer primitives
- `anchored_by` — a thread is anchored by a trust anchor
- `structured_by` — the fabric structure is defined by a standard/loom

**Functional Edges (how the fabric works):**
- `enables` — one element makes another possible
- `enforces` — one element ensures compliance of another
- `propagates_through` — a property flows through a path
- `degrades` — a defect reduces a property

**Compositional Edges (how things combine):**
- `composes_into` — primitives compose into patterns
- `inherits_from` — a derived identity inherits properties
- `projects_as` — an identity presents a specific facet in context

**Adversarial Edges (how defects relate):**
- `tears` — a threat creates a tear in the fabric
- `mitigated_by` — a defect is mitigated by a pattern or primitive
- `cascades_to` — damage propagates from one area to another

#PATH_DECISION: Target ~15-20 well-defined relationship types for V2, down from 42 in V1. Each type should be semantically distinct and used multiple times. Singleton relationship types indicate either the edge is wrong or the vocabulary is too granular.

### 4.4 Proposed Node Count and Distribution

Target for V2: **90-110 nodes, 120-150 edges**

| Layer | Estimated Nodes | Purpose |
|-------|----------------|---------|
| Layer 0: Loom | 15-17 | Standards and frameworks |
| Layer 1: Warp | 12-15 | Identity primitives, lifecycle, trust anchors |
| Layer 2: Weft | 15-18 | Enforcement, governance, operational primitives |
| Layer 3: Weave Patterns | 20-25 | Composition, enforcement, trust, operational patterns |
| Layer 4: Defects | 15-20 | Threat model as fabric defects |
| Layer 5: Properties | 6-8 | Emergent fabric properties |

The shift from V1: Layer 3 (weave patterns) is the new center of gravity. V1's center of gravity was enforcement (21 nodes). V2 recognizes that the *patterns of composition* — how identity is woven — are more important than the individual enforcement mechanisms.

---

## 5. Differentiation from V1

### 5.1 The Fundamental Shift

| Dimension | V1 | V2 |
|-----------|-----|-----|
| **Mental model** | Flat catalog of concepts | Layered fabric architecture |
| **Central question** | "What identity concepts exist?" | "How does identity form the substrate agents operate on?" |
| **Identity is...** | A feature agents have | The medium agents exist within |
| **Organization** | 5 categories (peer-level) | 6 layers (hierarchical, bottom-up dependency) |
| **Relationships** | 42 ad-hoc types | ~15-20 typed, semantically distinct relationships |
| **Threats** | External attacks on concepts | Structural defects in the fabric |
| **Standards** | Mapped to concepts they enable | Positioned as "looms" — the tools for fabric construction |
| **Novelty** | Good taxonomy (others have done this) | Architectural substrate (nobody has framed it this way) |

### 5.2 What V2 Adds That V1 Cannot Express

1. **Emergence.** V2 can express that "elasticity emerges from extensible primitives + loosely coupled patterns." V1 cannot express emergent properties at all.

2. **Composition.** V2 can express that "delegated identity is woven from agent identity + delegation primitive + consent primitive in a specific pattern." V1 can only say "delegated identity exists" and "it has edges to other things."

3. **Lifecycle.** V2 has explicit identity lifecycle states (genesis, activation, suspension, revocation, inheritance, dissolution). V1 has ephemeral vs. persistent but no transition model.

4. **Context.** V2 can express contextual identity projection — the same agent presenting different facets in different contexts. V1 has no concept of context-dependent identity.

5. **Fabric health.** V2 can model the *health* of the identity system as a whole (through emergent properties). V1 can only model individual concept states.

6. **Cascading failure.** V2's "runs" (propagating damage) model how a single compromise cascades through the fabric. V1 models individual threats in isolation.

7. **Weave tightness as a design dial.** V2 can express that a zero-trust weave is "tighter" than a trust-based weave, and that this is a design choice with tradeoffs. V1 has "zero trust" as a standard node but cannot express it as an architectural choice with measurable impact.

### 5.3 The Publishable Insight

The identity fabric concept is genuinely novel and potentially publishable/presentable. The key insight to communicate:

> **The industry is asking "How do we give agents identity?" when it should be asking "How do we make identity the fabric on which agents exist?"**
>
> This is the same paradigm shift that happened in networking: from "How do we connect servers?" to "How do we build a network fabric that compute exists within?" The identity fabric is to agentic systems what the network fabric is to modern data centers — the foundational substrate, not an added feature.

#EXPORT_CRITICAL: The identity fabric metaphor is not just an analogy — it is a structural architecture. The warp/weft/weave/property model provides a formal framework for reasoning about identity in agentic systems that no current taxonomy or product offers.

---

## 6. Open Questions and Uncertainties

#PLAN_UNCERTAINTY: **Multi-fabric scenarios.** Do enterprises have one identity fabric or many? If an agent crosses organizational boundaries, does it move between fabrics or does the fabric extend? The federation weave pattern addresses this partially, but the meta-question of fabric topology (single fabric vs. fabric mesh vs. fabric of fabrics) needs resolution.

#PLAN_UNCERTAINTY: **Fabric bootstrapping.** How is the first thread woven? Every fabric needs a bootstrap — an initial identity that exists before the fabric does. This is analogous to the PKI root CA problem. The V2 ontology should model this explicitly.

#PLAN_UNCERTAINTY: **Human-agent fabric boundary.** Where does the human identity plane end and the agent identity fabric begin? Are humans woven into the same fabric, or is there a separate human identity plane with bridges to the agent fabric? The crowd insights suggest the desire to "disentangle from human identity layers" — but total disentanglement may be neither possible nor desirable.

#PLAN_UNCERTAINTY: **Temporal dynamics.** The fabric metaphor is inherently spatial/structural. But identity in agentic systems is deeply temporal — identities are created, used, delegated, and destroyed in milliseconds. How does V2 model the temporal dimension? Is time a separate axis, or is it woven into the fabric as a thread type?

#PLAN_UNCERTAINTY: **Visualization implications.** A 6-layer fabric architecture is harder to visualize as a flat force-directed graph. The V2 visualization may need to be a layered/stacked view, a 3D fabric view, or a multi-panel view showing different layers. This affects the graph structure.

---

## 7. Recommendations for Planning Phase

1. **Start with Layer 1 (warp threads) and Layer 2 (weft threads).** Get the primitives right before designing patterns.

2. **Use Layer 3 (weave patterns) as the validation test.** If the primitives in Layers 1 and 2 cannot compose into the expected patterns in Layer 3, the primitives are wrong.

3. **Model fabric properties (Layer 5) as computed derivations.** Each property should have explicit "woven_from" edges tracing back to the patterns and primitives that produce it.

4. **Limit relationship types to ~15-20.** Use a strict controlled vocabulary. Every relationship type must be used at least 3 times.

5. **Resolve the Layer 0 loom before building.** Which standards are in scope? The V1 list plus A2A, ACP, SCIM, and OpenPubkey seems right, but this should be confirmed.

6. **Design the visualization as a layered fabric view**, not a flat force-directed graph. The layers are the structure — losing them in a force layout would lose the core insight.

7. **The "security_policies" dangling reference from V1 must not recur.** Implement validation: every edge target must exist as a node.

#EXPORT_CRITICAL: The planning phase should produce a complete node list and edge list for each layer BEFORE building the graph data. The architecture comes first; the data is derived from it.

---

*End of research document. Ready for planning phase.*
