# V3 Agent Identity Architecture - Ontology Plan

**Source:** deep-analysis/analysis.md Dimension 4 (MVP 20-node ontology)
**Approach:** Drop fabric metaphor. Use standard architecture terms. 3 layers.

## Layers (renamed from fabric)

| Layer | Name | Description |
|-------|------|-------------|
| Core | Identity Primitives | The foundational entities |
| Function | Security Functions | Operational capabilities |
| Pattern | Composed Patterns | Higher-order behaviors |

## 20 Nodes

### Core (4 nodes)
1. **Agent Identity** - Foundational persistent identity for an AI agent (UUID + public key + metadata)
2. **Workload Identity** - SPIFFE-based runtime identity for the agent's compute environment
3. **Root of Trust** - Cryptographic trust anchor (PKI root CA or cloud KMS)
4. **Identity Lifecycle** - State machine: create → activate → suspend → revoke → dissolve

### Function (11 nodes)
5. **Authentication** - Verify identity claims (OIDC/OAuth)
6. **Authorization** - Decide permissions (OPA/Cedar policy engine)
7. **Policy** - Declarative rules governing access decisions
8. **Delegation** - Transfer authority from one identity to another
9. **Scope Boundary** - Define/enforce permission limits per agent
10. **Credential Store** - Secure storage for keys, tokens, secrets (Vault/KMS)
11. **Token Lifecycle** - Issue, validate, refresh, revoke tokens (JWT)
12. **Audit** - Record all agent actions for accountability
13. **Federation** - Cross-org identity bridging
14. **Human Approval Gate** - HITL control for high-risk actions
15. **Discovery** - How agents find and verify each other (registry/DNS)

### Pattern (5 nodes)
16. **Attestation** - Cryptographic proof of agent/model provenance
17. **Ephemeral Identity** - Short-lived, auto-expiring credentials
18. **Delegated Identity** - On-behalf-of flows (agent acting for human/agent)
19. **Continuous Verification** - Ongoing re-verification (zero-trust applied)
20. **Scope Attenuation** - Delegated scope strictly narrower than delegator's

## Edges (~35)

### Core internal
- Root of Trust → Agent Identity (anchors)
- Root of Trust → Workload Identity (anchors)
- Agent Identity → Identity Lifecycle (has_state)
- Workload Identity → Agent Identity (binds_to)

### Core → Function
- Agent Identity → Authentication (verified_by)
- Agent Identity → Authorization (governed_by)
- Agent Identity → Audit (monitored_by)
- Agent Identity → Discovery (registered_in)
- Workload Identity → Credential Store (stores_in)
- Identity Lifecycle → Token Lifecycle (drives)

### Function internal
- Authentication → Authorization (enables)
- Policy → Authorization (governs)
- Policy → Delegation (governs)
- Delegation → Scope Boundary (constrained_by)
- Credential Store → Token Lifecycle (manages)
- Federation → Discovery (extends)
- Human Approval Gate → Authorization (gates)
- Audit → Human Approval Gate (records)
- Scope Boundary → Token Lifecycle (encoded_in)

### Function → Pattern
- Authentication → Continuous Verification (enables)
- Delegation → Delegated Identity (creates)
- Delegation → Scope Attenuation (requires)
- Token Lifecycle → Ephemeral Identity (issues)
- Credential Store → Attestation (proves)
- Authorization → Scope Attenuation (enforces)

### Pattern internal
- Delegated Identity → Scope Attenuation (constrained_by)
- Ephemeral Identity → Continuous Verification (requires)
- Attestation → Continuous Verification (feeds)
- Delegated Identity → Ephemeral Identity (often_uses)

### Pattern → Core (feedback)
- Continuous Verification → Authentication (re-triggers)
- Scope Attenuation → Scope Boundary (narrows)
- Attestation → Agent Identity (validates)

## Edge Type Vocabulary (10 types - down from V2's 17)

| Type | Meaning |
|------|---------|
| anchors | Trust foundation |
| verified_by | Identity verification |
| governed_by | Policy control |
| enables | Makes possible |
| governs | Controls/regulates |
| constrained_by | Limits scope |
| creates | Produces |
| requires | Dependency |
| monitors/records | Observes |
| validates | Confirms correctness |

## Shareable Text Format

Output as clean Markdown with:
- Layer-grouped node table (id, name, description, implements_with)
- Edge list as readable sentences
- ASCII architecture diagram
- Pasteable into docs/LinkedIn/Slack

## Example Trace

A 3-agent task execution showing identity plane interactions:

**Scenario:** User asks orchestrator to analyze a dataset
1. User → Human Approval Gate → grants Delegated Identity to Orchestrator
2. Orchestrator authenticates (OIDC) → gets scoped JWT
3. Orchestrator delegates to Data Agent → Scope Attenuation (read-only)
4. Data Agent gets Ephemeral Identity (5min TTL)
5. Data Agent authenticates to external DB → Continuous Verification
6. Data Agent delegates to Compute Agent → further attenuation (compute-only)
7. Compute Agent runs, returns result
8. All actions → Audit trail with full delegation chain
9. Ephemeral identities dissolve → Identity Lifecycle

**Visualization:** Two-lane diagram
- Top lane: Agent execution (data plane)
- Bottom lane: Identity interactions (control plane)
- Vertical connectors show which identity operation supports which agent action
