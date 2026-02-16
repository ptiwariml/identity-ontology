# Deep Multi-Dimensional Analysis: Identity Fabric Ontology V2

**Date:** 2026-02-15
**Subject:** 103-node, 168-edge, 6-layer "Identity Fabric" ontology for agentic AI identity management
**Verdict:** Over-engineered. Needs to be stripped to ~20 nodes to be useful.

---

## Dimension 1: Complexity Audit

### Raw Numbers

| Layer | Nodes | "Real" (code-worthy) | "Organizational" (diagram-only) | Real % |
|-------|-------|----------------------|----------------------------------|--------|
| L0: Loom (Standards) | 16 | 0 | 16 | 0% |
| L1: Warp (Identity Primitives) | 14 | 6 | 8 | 43% |
| L2: Weft (Functional Primitives) | 20 | 10 | 10 | 50% |
| L3: Weave (Composite Patterns) | 27 | 5 | 22 | 19% |
| L4: Defects (Threat Model) | 18 | 0 | 18 | 0% |
| L5: Properties (Emergent) | 8 | 0 | 8 | 0% |
| **TOTAL** | **103** | **~21** | **~82** | **20%** |

### Breakdown

**Layer 0 (16 nodes) -- 0% implementable as nodes.** These are external standards (OAuth, OIDC, SPIFFE, JWT, etc.). You don't "implement" them as nodes in your system -- you _use_ them. OAuth is a dependency, not a component. Listing 16 standards as first-class nodes is like listing "Python" and "Linux" as nodes in your application architecture. They are context, not entities. These belong in a "standards referenced" footnote, not in the graph.

**Layer 1 (14 nodes) -- 6 are real.** The identity types (agent_identity, workload_identity, service_identity, instance_identity) are legitimate distinctions an engineer would model. model_identity is debatable (it's really a metadata attribute of agent_identity, not a separate identity). root_of_trust and attestation_anchor are real crypto concepts. But the 6 lifecycle states (genesis, activation, suspension, revocation, inheritance, dissolution) are a state machine, not 6 separate nodes. A real system has one `identity` table with a `status` column. Modeling each status as a separate ontology node is taxonomy padding. trust_seed is root_of_trust with a different name.

**Layer 2 (20 nodes) -- 10 are real.** Authentication, authorization, attestation, policy, audit, delegation, federation, revocation, rotation -- these are legitimate functional concepts. But the ontology double-counts: `accountability` is just what `audit` produces. `compliance` is a policy category, not a separate concept. `negotiation` is just the handshake phase of authentication/federation. `identity_context`, `trust_boundary`, `credential_store`, `token_lifecycle` -- these are implementation details elevated to ontological status. `scope_boundary` is a synonym for "permissions."

**Layer 3 (27 nodes) -- 5 are real, maybe.** This is where the ontology goes off the rails. 27 "composite patterns" is absurd. Most of these are just combinations of L2 concepts with new names. `zero_trust_weave` = authentication + authorization applied continuously. `least_privilege_weave` = authorization with tight scopes. `defense_in_depth` = multiple layers of authn/authz. These aren't distinct implementable things -- they are design principles you apply to the ~10 real components. An engineer would never write a `ZeroTrustWeave` class. They'd write an auth middleware that checks tokens on every request. The 5 that have _some_ claim to being real: `delegated_identity` (OAuth on-behalf-of), `ephemeral_identity` (short-lived tokens), `human_authorization_bridge` (HITL approval), `identity_orchestration` (multi-IDP routing), `hot_credential_rotation` (key rotation without downtime).

**Layer 4 (18 nodes) -- 0% implementable as nodes.** Threats are not things you build. They are things that happen to things you build. Listing 6 threat categories + 12 specific threats as nodes in an identity system is like putting "fire" and "flood" as nodes in your building's architecture diagram. These belong in a threat model document (like a STRIDE analysis), not in the system ontology. And the fabric metaphor names (tears, fraying, pilling, runs, moth holes, unraveling) make the threats _harder_ to understand, not easier.

**Layer 5 (8 nodes) -- 0% implementable.** These are quality attributes (elasticity, durability, coherence, etc.). You don't implement "tensile strength." These are evaluation criteria or SLA metrics. They would appear in a requirements doc, not a system design.

### The Honest Count

**~21 of 103 nodes represent things an engineer would actually implement.** The other 82 are: standards references (16), lifecycle states that should be enum values (6), threat descriptions (18), quality attributes (8), design principles repackaged as components (22), and duplicate/synonym concepts (~12).

**That's 80% taxonomy padding.**

---

## Dimension 2: Implementability Score

### If 5 engineers had 3 months...

They could implement roughly **15-20%** of this ontology as a working system. Here's why:

The ontology conflates three different things:
1. **A system to build** (identity service for agents) -- ~20 nodes
2. **Standards to reference** (OAuth, SPIFFE, etc.) -- 16 nodes (not buildable, just dependencies)
3. **Documentation** (threats, properties, design patterns) -- ~67 nodes (not code, just prose)

You can't "implement" a threat or an emergent property. You can build defenses and measure outcomes.

### First 10 things to build (in order)

| Priority | What | Why |
|----------|------|-----|
| 1 | Agent Identity Registry | The core: a service that mints and stores agent identities with unique IDs |
| 2 | Authentication (OIDC/OAuth integration) | Agents need to prove who they are. Use existing OIDC, don't reinvent. |
| 3 | Authorization (policy engine) | Decide what an authenticated agent can do. OPA or Cedar. |
| 4 | Credential Store (vault) | Securely store agent credentials. Use Vault or cloud KMS. |
| 5 | Token Lifecycle (JWT issuance + rotation) | Issue short-lived JWTs, handle refresh, revoke on demand. |
| 6 | Delegation (on-behalf-of flows) | Agent A acts on behalf of Agent B or Human H. Core OAuth pattern. |
| 7 | Audit Log | Record every agent action with identity, timestamp, resource, outcome. |
| 8 | Workload Identity (SPIFFE integration) | For agents running as services/workloads, bind to SPIFFE IDs. |
| 9 | Scope Management | Define and enforce permission boundaries per agent. |
| 10 | Human Approval Bridge | HITL gates for sensitive agent actions. |

### Last 10 things to build (or never)

| Priority | What | Why it's last |
|----------|------|---------------|
| 94 | Behavioral Attestation | Research-grade. Detecting identity by behavior patterns is an ML research problem. |
| 95 | Intent Binding | Aspirational. Binding agent intent to identity before execution requires solved alignment. |
| 96 | Transitive Trust | Highly theoretical. Trust propagation with attenuation is an active research area. |
| 97 | Identity Orchestration | Only matters at enormous scale with 5+ IDPs. Premature for most. |
| 98 | Peer Trust Pattern | P2P agent trust without central authority -- interesting but years away. |
| 99 | Contextual Identity | Agents projecting different identity facets -- complex, niche, premature. |
| 100 | Composite Identity | Multiple identities woven into one surface -- unclear if this is ever needed. |
| 101 | Graceful Degradation | Admirable goal but you can't design this upfront; it emerges from good engineering. |
| 102 | Identity Recovery | Build incident response procedures, not an "identity recovery pattern." |
| 103 | Trust Bootstrapping | In practice, you just create a root CA or use your cloud provider's. Not a "pattern." |

### Critical Path (prerequisites for everything else)

```
Agent Identity Registry
    --> Authentication (can't authorize without authn)
        --> Authorization (can't scope without authz)
            --> Audit (can't be accountable without logging)
                --> Everything else
```

The credential store and token lifecycle run in parallel with the auth stack. Everything else in the 103-node ontology either depends on these 5 things or is optional.

---

## Dimension 3: Industry Reality Gap

### Comparison to Real IAM Products

| System | Core Concepts Exposed to Users | Complexity |
|--------|-------------------------------|------------|
| OAuth 2.0 spec | ~10 (client, resource owner, auth server, access token, refresh token, scope, grant type, redirect URI, authorization code, consent) | Low |
| Okta admin console | ~20 (users, groups, apps, policies, rules, tokens, scopes, claims, IdPs, authorization servers, sessions, factors, hooks, workflows) | Medium |
| AWS IAM | ~15 (users, groups, roles, policies, permissions, resources, conditions, principals, trust policies, access keys, MFA, STS, service-linked roles) | Medium |
| Kubernetes RBAC | ~8 (subjects, roles, cluster roles, bindings, service accounts, namespaces, API groups, verbs) | Low |
| **This ontology** | **103** | **Extreme** |

### Is the jump from ~20 to 103 justified?

No. Here's the math:

**What agentic AI adds to traditional IAM (genuinely new problems):**

1. **Non-human actors that can spawn sub-actors** -- Delegation chains with agent-to-agent authority transfer. Traditional IAM has service accounts and role assumption, but not recursive spawning. This adds maybe 3-5 new concepts (agent identity, delegation chain, scope attenuation, spawn authority, ephemeral credentials).

2. **Model provenance** -- Knowing which model backbone is behind an agent. Traditional IAM doesn't track "what software is this user running." This adds 1-2 concepts (model attestation, model identity).

3. **Autonomous action without human in the loop** -- Agents act continuously without logout/session boundaries. Traditional IAM has session management; agent IAM needs continuous authorization. This adds 2-3 concepts (continuous verification, JIT authorization, human approval gates).

4. **Multi-agent coordination** -- Agents discovering and authenticating to each other. Traditional IAM has service-to-service auth (mTLS, SPIFFE). The agent version adds maybe 1-2 concepts (agent discovery, agent-to-agent protocol).

**Total genuinely new concepts: 8-12.** Add those to a traditional IAM baseline of ~15-20 concepts, and you get **23-32 concepts** for a comprehensive agent IAM system.

Going from 30 to 103 is not justified by complexity -- it's justified by the desire to create an impressively large ontology. The extra 70+ nodes are reorganization of the same concepts at different abstraction levels, plus a threat model and quality attributes that don't belong in a system ontology.

### What do the crowd_speak.txt authors actually need?

Reading the four perspectives in crowd_speak.txt, their needs are concrete and narrow:

| Author | What They Need | Ontology Nodes That Address It | Ontology Nodes That Don't Help |
|--------|---------------|-------------------------------|-------------------------------|
| Author 1 (identity = accountability) | Durable identity, permission binding, audit trail | agent_identity, authorization, audit | 95% of the rest |
| Author 2 (enterprise IAM) | Agent-specific authn/authz, least-privilege, JIT, audit, governance, independence from human IAM | authentication, authorization, delegation, audit, human_consent | Layers 3-5 entirely |
| Author 3 (agentic infra) | Trust layer: policy + identity + risk | policy, agent_identity, risk_assessment | Fabric metaphor, threat taxonomy |
| Author 4 (Strata.io pitch) | Multi-IDP orchestration, agent-native identity, JIT access, audit, zero app rewrites | identity_orchestration, agent_native_identity, jit_authorization, audit | 80 nodes they'd never reference |

**The pattern is clear:** practitioners want 10-15 concrete capabilities. The ontology gives them 103 nodes of theory.

Author 4 (Strata.io) is the most telling: they built a real product (Maverics) and describe it with about 5 concepts: identity orchestration, agent-native identity, JIT access, audit, and zero-rewrite integration. Their entire product fits in ~5 nodes of this 103-node ontology.

---

## Dimension 4: Minimum Viable Identity Fabric

### Target: 20 nodes

Here is the stripped-down ontology that covers everything the industry actually needs:

#### KEEP (20 nodes)

| # | Concept | Layer | Why Essential |
|---|---------|-------|---------------|
| 1 | **Agent Identity** | Core | The foundational entity. An agent must have an identity to do anything. Without this, nothing else exists. |
| 2 | **Workload Identity** | Core | Agents run as workloads. SPIFFE-based identity for the runtime. Distinct from the logical agent identity. |
| 3 | **Root of Trust** | Core | Cryptographic anchor. Every identity chain terminates here. PKI or cloud KMS root. |
| 4 | **Authentication** | Function | Proving identity. The gateway to everything. |
| 5 | **Authorization** | Function | Deciding permissions. The enforcement point. |
| 6 | **Policy** | Function | Rules that govern authz decisions. OPA/Cedar. |
| 7 | **Delegation** | Function | Agent A grants Agent B authority. The core agentic-specific capability. |
| 8 | **Scope Boundary** | Function | What an agent can access. Permissions, scopes, resource boundaries. |
| 9 | **Credential Store** | Function | Secure storage for keys, tokens, secrets. Vault/KMS integration. |
| 10 | **Token Lifecycle** | Function | Issue, validate, refresh, revoke tokens. The operational mechanics of authn/authz. |
| 11 | **Audit** | Function | Record all agent actions. Non-negotiable for compliance and debugging. |
| 12 | **Federation** | Function | Cross-org identity. Agents span organizational boundaries. |
| 13 | **Human Approval Gate** | Function | HITL control for high-risk agent actions. The human-agent bridge. |
| 14 | **Discovery** | Function | How agents find and verify each other. Registry/DNS-like. |
| 15 | **Attestation** | Function | Cryptographic proof of agent/model provenance. |
| 16 | **Ephemeral Identity** | Pattern | Short-lived, auto-expiring agent credentials. Critical for security. |
| 17 | **Delegated Identity** | Pattern | On-behalf-of flows. Agent acting for human or another agent. |
| 18 | **Continuous Verification** | Pattern | Don't trust-once; re-verify continuously. The agent-specific zero-trust application. |
| 19 | **Scope Attenuation** | Pattern | Delegated scope must be narrower than delegator's. Prevents privilege escalation. |
| 20 | **Identity Lifecycle** | Core | Single node for the state machine: create, activate, suspend, revoke, dissolve. One concept, not six nodes. |

#### CUT (83 nodes) -- with reasons

**Layer 0 Standards (all 16 cut):**
These are implementation choices, not ontology nodes. OAuth, OIDC, SPIFFE, JWT -- these go in an "Implementation Guide" document, not the ontology. You don't model your dependencies as entities in your system. Reason: reference material, not architecture.

**Layer 1 cuts (8 of 14):**
- `model_identity` -- Metadata attribute of agent_identity, not a separate identity type. Add a `model` field to agent_identity.
- `instance_identity` -- An agent's running instance is tracked by workload_identity (SPIFFE already handles this).
- `service_identity` -- Same as workload_identity in practice. SPIFFE doesn't distinguish.
- `attestation_anchor` -- Subsumed into attestation. The anchor is just "what the attestation refers to."
- `trust_seed` -- Synonym for root_of_trust at bootstrap time. Same concept, different moment.
- `identity_genesis` through `identity_dissolution` (6 lifecycle states) -- Collapsed into single "Identity Lifecycle" node. These are enum values, not entities.

**Layer 2 cuts (10 of 20):**
- `accountability` -- Produced by audit. Not a separate concept.
- `compliance` -- A type of policy. Not a separate concept.
- `negotiation` -- Phase of authentication/federation handshake. Not independent.
- `risk_assessment` -- Input to authorization decisions. Configuration of the policy engine, not a standalone concept.
- `rotation` -- Part of token lifecycle. Not independent.
- `revocation` -- Part of token lifecycle. Not independent.
- `identity_context` -- Runtime state, not an ontology entity. It's "the current request's metadata."
- `trust_boundary` -- A configuration of scope_boundary at federation points. Not independent.

**Layer 3 cuts (22 of 27):**
- `proxy_identity` -- Minor variant of delegated_identity. Same implementation.
- `composite_identity` -- Theoretical. No one builds this. An agent has one identity.
- `contextual_identity` -- Aspirational. In practice, agents present one identity per request.
- `zero_trust_weave` -- Design principle, not a component. You apply zero trust to authn/authz, you don't build a "zero trust weave."
- `jit_authorization` -- Feature of the authorization engine, not a separate pattern. Configure your policy engine for JIT.
- `least_privilege_weave` -- Design principle applied to authorization/scope. Not buildable.
- `defense_in_depth` -- Architecture principle, not a component.
- `hierarchical_trust` -- How delegation works. Already covered by delegation + scope_attenuation.
- `peer_trust_pattern` -- Research-grade P2P trust. Years away from production.
- `federated_trust` -- Already covered by federation.
- `transitive_trust` -- Research-grade. Covered by delegation chains in practice.
- `identity_discovery_protocol` -- Just "discovery" with a fancier name. Already kept.
- `trust_bootstrapping` -- In practice: create a root CA, issue first cert. Procedure, not component.
- `graceful_degradation` -- Ops practice, not a component. You design for it; you don't build a "degradation pattern."
- `hot_credential_rotation` -- Feature of token_lifecycle. Not a separate component.
- `human_authorization_bridge` -- Renamed to "Human Approval Gate" and kept.
- `identity_orchestration` -- Premature. Only needed at massive multi-IDP scale. Add later.
- `behavioral_attestation` -- ML research problem. Not implementable today.
- `intent_binding` -- Requires solved alignment. Science fiction for now.
- `identity_recovery` -- Incident response procedure, not a system component.
- `agent_native_identity` -- Already what agent_identity IS. Redundant.
- `identity_health_monitor` -- Feature of audit/observability tooling, not a standalone component.
- `anomaly_detection` -- ML feature, not an identity concept. Belongs in security monitoring.

**Layer 4 (all 18 cut):**
Threats belong in a threat model document, not in the system ontology. You would reference OWASP's agentic threat list or do a STRIDE analysis. Modeling "credential compromise" and "permission drift" as ontology nodes is category confusion. These are risks you mitigate, not things you build.

**Layer 5 (all 8 cut):**
Quality attributes belong in a requirements or SLA document. "Elasticity" and "tensile strength" are evaluation criteria. You measure them; you don't implement them as system components.

### The MVP Ontology

```
                    +-----------------+
                    | Root of Trust   |
                    +--------+--------+
                             |
                    +--------v--------+
                    | Agent Identity  |<------> Identity Lifecycle
                    +--------+--------+         (create/activate/suspend/revoke)
                             |
              +--------------+--------------+
              |              |              |
    +---------v--+  +--------v---+  +-------v--------+
    | Workload   |  | Attestation|  | Credential     |
    | Identity   |  |            |  | Store          |
    +------------+  +------------+  +--------+-------+
                                             |
              +------------------------------+
              |              |               |
    +---------v--+  +--------v---+  +--------v-------+
    | AuthN      |  | AuthZ      |  | Token          |
    |            |  | + Policy   |  | Lifecycle      |
    +-----+------+  +-----+------+  +----------------+
          |               |
    +-----v------+  +-----v------+  +----------------+
    | Delegation |  | Scope      |  | Audit          |
    |            |  | Boundary   |  |                |
    +-----+------+  +-----+------+  +----------------+
          |               |
    +-----v---------+-----v------+  +----------------+
    | Delegated     | Scope      |  | Federation     |
    | Identity      | Attenuation|  |                |
    +---------------+------------+  +-------+--------+
                                            |
    +----------------+  +----------+  +-----v--------+
    | Ephemeral      |  | Human    |  | Discovery    |
    | Identity       |  | Approval |  |              |
    +----------------+  | Gate     |  +--------------+
                        +----------+
    +----------------+
    | Continuous     |
    | Verification   |
    +----------------+
```

**20 nodes. ~30-35 edges. Implementable by 3 engineers in 2 months.**

---

## Dimension 5: The "Are We Screwed?" Question

### Is agentic IAM inherently harder than traditional IAM?

**Yes, but not 5x harder. Maybe 1.5x harder.**

The genuinely new challenges:

1. **Recursive delegation.** Humans delegate to agents who spawn sub-agents who call tools. Traditional IAM handles 2 levels (user -> service account). Agent IAM needs N levels. This is harder, but it's a solved problem in capability-based security systems (see: Macaroons, ZCAP-LD). Difficulty multiplier: 1.3x.

2. **No natural session boundary.** Humans log in and log out. Agents run 24/7. Credential management is harder because there's no "session." But this is essentially the same problem as long-running service-to-service auth, which is solved (SPIFFE, mTLS with auto-rotation). Difficulty multiplier: 1.1x.

3. **Autonomy and accountability gap.** When an agent acts autonomously, who is accountable? This is genuinely new and genuinely hard -- but it's a governance/legal problem, not a technical IAM problem. The technical solution is audit logging (solved). The hard part is organizational policy. Difficulty multiplier: 1.0x for tech, 2.0x for governance.

4. **Model provenance.** Knowing what model is behind an agent is new. But it's just attestation -- "this agent is running Claude 3.5 Sonnet, signed by Anthropic." Verifiable credentials handle this. Difficulty multiplier: 1.2x.

5. **Agent-to-agent authentication.** Agents authenticating to each other at scale without human intervention. This is just service mesh auth (Istio, Linkerd already do this). Difficulty multiplier: 1.0x.

**Overall: agentic IAM is a moderate extension of existing IAM, not a paradigm shift.**

### Will the industry converge on simplicity?

**Yes. It will look like OAuth's evolution -- messy at first, then a dominant simple pattern emerges.**

Evidence:
- OAuth started as a zoo (OAuth 1.0a, OAuth 2.0 with 5 grant types, various token formats). It converged to: OIDC + JWT + PKCE. Three concepts that handle 90% of use cases.
- SPIFFE started as a Google internal project, became a CNCF standard, and now most service mesh identity is SPIFFE-based. One concept: workload identity = SPIFFE ID + X.509 SVID.
- The agent identity space is in the "messy zoo" phase right now. Multiple proposals (A2A, MCP auth, OpenPubkey, DIDs for agents). Within 2-3 years, 1-2 will win.

**Prediction: by 2028, agent identity will converge on OIDC+SPIFFE+short-lived-JWTs, with maybe one new standard for delegation chains.** It won't be a new paradigm. It will be extensions to existing standards.

### Honest timeline for agent identity standards maturity

| Milestone | Timeline | Confidence |
|-----------|----------|------------|
| De facto patterns emerge (OAuth-for-agents conventions) | 2026-2027 | High |
| 1-2 standards proposals get serious traction | 2027-2028 | Medium |
| IETF/W3C/CNCF standardization begins | 2028-2029 | Medium |
| Broad enterprise adoption of agent identity standards | 2029-2031 | Medium |
| The problem feels "solved" like web auth does today | 2031+ | Low confidence on timing |

We're 5+ years from "solved." But the foundational tech (OIDC, SPIFFE, JWTs, policy engines) already exists.

### PKI or CORBA?

**Closer to PKI than CORBA, but with an important caveat.**

PKI succeeded because:
- The underlying problem (proving identity online) was real and unsolvable without it
- The crypto primitives were sound
- The complexity was hidden behind simple APIs (HTTPS "just works")
- It was centralized enough to be manageable (browser trust stores, CA hierarchy)

CORBA failed because:
- It tried to standardize everything upfront before use cases were clear
- The spec was enormous and internally inconsistent
- Simpler alternatives (REST, HTTP) solved 80% of the problem with 10% of the complexity
- It was designed by committee for theoretical completeness, not practical utility

**This V2 ontology has strong CORBA energy.** 103 nodes, 168 edges, 17 relationship types, 6 layers, a textile metaphor -- this is designing the cathedral before anyone has laid a brick. The threat taxonomy as ontology nodes, the emergent properties as first-class entities, the 27 "weave patterns" -- this is theoretical completeness over practical utility.

**The winning approach will be PKI-like:** a small number of core primitives (agent ID, credential, policy, delegation token) with the complexity hidden behind libraries and SDKs. It will feel boring. It will use existing standards. It will fit in a README, not a 103-node graph.

**My prediction: this ontology will be a useful research artifact, but the actual agent identity systems that get adopted will use 15-25 of these concepts and ignore the rest.**

---

## Dimension 6: The Fabric Metaphor

### Does the textile metaphor help?

**No. It actively hurts comprehension.**

Let's test it. Here's a sentence from the ontology:

> "Pilling (Surface Degradation): Category of defects where accumulated surface debris degrades identity hygiene"

Now the same concept without the metaphor:

> "Credential Rot: Security debt that accumulates when permissions and credentials aren't regularly cleaned up"

Which one does an engineer understand faster?

More examples:

| Fabric Metaphor | Plain Language | Clarity Winner |
|----------------|----------------|----------------|
| "Warp threads" | "Identity primitives" | Plain -- "warp" requires textile knowledge |
| "Weft threads" | "Security functions" | Plain -- "weft" requires textile knowledge |
| "Weave patterns" | "Composed behaviors" | Tie -- "weave" is at least suggestive |
| "Tears in the fabric" | "Security breaches" | Plain -- everyone knows what a breach is |
| "Moth holes" | "Insider threats" | Plain -- "moth holes" is cute but obscure |
| "Tensile strength" | "Load resistance" | Plain -- "tensile strength" is physics jargon |
| "Fabric elasticity" | "Extensibility" | Plain -- standard software architecture term |
| "Loom" | "Standards layer" | Plain -- nobody calls standards a "loom" |
| "Runs (Propagating Damage)" | "Cascading failures" | Plain -- "runs" means something different in software |

**Score: 0 out of 9 cases where the fabric metaphor is clearer.**

The metaphor has three problems:

1. **It requires domain translation.** Every reader must first learn the textile domain, then translate back to security. This doubles cognitive load. Nobody comes to an agent identity doc knowing what "pilling" means in security.

2. **It creates false precision.** The difference between "tears" and "runs" and "fraying" feels meaningful in the metaphor but maps to fuzzy overlapping security concepts. A credential compromise is a "tear" but also causes "runs" (cascading damage) and contributes to "fraying" (degraded coverage). The metaphor categories don't cleanly partition the threat space.

3. **It alienates practitioners.** Security engineers, IAM architects, and compliance teams speak a shared language: authentication, authorization, delegation, least privilege, zero trust. Replacing that with warp/weft/weave/loom means every meeting starts with "let me explain the metaphor." This is a communication tax on every interaction.

### Would a simpler architecture be more useful?

**Yes. A standard layered architecture with plain names would be dramatically more useful.**

```
Layer 3: Composed Patterns  (delegated identity, ephemeral identity, etc.)
Layer 2: Security Functions  (authn, authz, delegation, audit, etc.)
Layer 1: Identity Primitives (agent identity, workload identity, credentials)
Layer 0: Standards           (OIDC, SPIFFE, JWT -- as references, not nodes)
```

No warp. No weft. No loom. No fabric defects. Just layers with clear names.

### Is there a better metaphor?

**Drop metaphors entirely.**

The best architecture documents use precise technical language, not analogies. Nobody describes the TCP/IP stack as "a highway system with on-ramps and off-ramps." They say: application layer, transport layer, network layer, link layer. Clear, literal, unambiguous.

If you must have a metaphor, the closest useful one is **"identity mesh"** -- which is already used in the industry (Gartner's identity fabric/mesh concept, but without the textile deep-dive). It suggests interconnection without prescribing warp, weft, loom, or pilling.

But honestly: just call it "Agent Identity Architecture" and use standard architecture terms. The content should do the work, not the metaphor.

---

## Summary: The Verdict

| Question | Answer |
|----------|--------|
| How many nodes are real? | ~21 of 103 (20%) |
| Implementable in 3 months? | ~15-20% of the ontology |
| Is the complexity justified? | No. Industry products use 10-20 concepts. |
| MVP size? | 20 nodes, not 103 |
| Is agentic IAM uniquely hard? | Somewhat. 1.5x traditional IAM, not 5x. |
| Will it converge to simplicity? | Yes. OIDC + SPIFFE + JWT extensions. 3-5 years. |
| PKI or CORBA? | This ontology has CORBA energy. The winning solution will be PKI-like. |
| Does the fabric metaphor help? | No. It hurts comprehension in every tested case. |

### Recommendation

1. **Kill the fabric metaphor.** Use standard architecture terminology.
2. **Strip to 20 nodes.** Use the MVP list from Dimension 4.
3. **Move standards to a reference table,** not the graph.
4. **Move threats to a separate threat model document** (STRIDE or OWASP format).
5. **Move quality attributes to a requirements document.**
6. **Build the 20-node system.** Ship it. Learn what's missing. Add concepts only when real users hit real walls.
7. **Call it "Agent Identity Architecture"** not "Identity Fabric Ontology."

The goal is not to model everything that could possibly matter. The goal is to build something that works, that engineers can implement, and that practitioners can understand in 15 minutes. This V2 ontology fails all three tests. The concepts inside it are largely correct -- the problem is that it tries to be a complete theory of agent identity when what the world needs is a practical blueprint.

**Build the 20-node version. Ship it. Iterate.**
