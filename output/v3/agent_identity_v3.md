# Agent Identity Architecture v3
## A Practical Blueprint for Agentic AI Identity Management

**20 concepts. 37 relationships. Implementable by 3 engineers in 2 months.**

---

## Why This Exists

AI agents are not users with API keys. They operate autonomously, delegate to each other, and execute tasks across organizational boundaries. Traditional identity systems (RBAC, OIDC for humans) fail when agents spawn sub-agents, transfer authority mid-task, or need credentials that live for 90 seconds. This architecture defines the primitives, functions, and patterns needed to make agent identity practical, secure, and auditable.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│  PATTERN LAYER (Composed Behaviors)                        │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │ Attestation │  │  Ephemeral   │  │    Delegated     │  │
│  │             │  │   Identity   │  │     Identity     │  │
│  └─────────────┘  └──────────────┘  └──────────────────┘  │
│  ┌─────────────────────┐  ┌────────────────────────────┐  │
│  │ Continuous Verify   │  │   Scope Attenuation        │  │
│  └─────────────────────┘  └────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↑↓
┌─────────────────────────────────────────────────────────────┐
│  FUNCTION LAYER (Security Operations)                      │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────────┐  ┌─────────┐ │
│  │ Auth │  │Authz │  │Policy│  │Delegation│  │  Scope  │ │
│  └──────┘  └──────┘  └──────┘  └──────────┘  └─────────┘ │
│  ┌──────────┐  ┌──────────┐  ┌──────┐  ┌──────────────┐  │
│  │ Cred     │  │  Token   │  │Audit │  │  Federation  │  │
│  │ Store    │  │Lifecycle │  └──────┘  └──────────────┘  │
│  └──────────┘  └──────────┘  ┌─────────┐  ┌───────────┐  │
│                               │ Human   │  │ Discovery │  │
│                               │Approval │  └───────────┘  │
│                               └─────────┘                  │
└─────────────────────────────────────────────────────────────┘
                            ↑↓
┌─────────────────────────────────────────────────────────────┐
│  CORE LAYER (Identity Primitives)                          │
│  ┌──────────────┐  ┌───────────────┐  ┌────────────────┐  │
│  │   Agent      │  │   Workload    │  │  Root of Trust │  │
│  │  Identity    │←─│   Identity    │←─│   (PKI/KMS)    │  │
│  └──────────────┘  └───────────────┘  └────────────────┘  │
│         ↓                                                   │
│  ┌───────────────────────┐                                 │
│  │  Identity Lifecycle   │                                 │
│  │  (Create→Revoke→...)  │                                 │
│  └───────────────────────┘                                 │
└─────────────────────────────────────────────────────────────┘
```

---

## Layer 1: Core (Identity Primitives)

| Concept | What It Is | Build With |
|---------|-----------|------------|
| **Agent Identity** | Foundational persistent identity for an AI agent | UUID + public key + OIDC client registration |
| **Workload Identity** | SPIFFE-based runtime identity for the agent's compute environment | SPIFFE ID (spiffe://domain/agent/name) |
| **Root of Trust** | Cryptographic trust anchor for all identity claims | PKI root CA or cloud KMS root key |
| **Identity Lifecycle** | State machine managing identity from creation to dissolution | State machine enum: CREATED, ACTIVE, SUSPENDED, REVOKED, DISSOLVED |

---

## Layer 2: Function (Security Operations)

| Concept | What It Is | Build With |
|---------|-----------|------------|
| **Authentication** | Verify identity claims to establish trust | OIDC Authorization Code + PKCE or client_credentials |
| **Authorization** | Decide what an authenticated identity can do | OPA/Cedar policy engine |
| **Policy** | Declarative rules governing access decisions | Rego/Cedar policy files |
| **Delegation** | Transfer authority from one identity to another | OAuth 2.0 token exchange (RFC 8693) |
| **Scope Boundary** | Define and enforce permission limits per agent | OAuth scopes + resource indicators |
| **Credential Store** | Secure storage for keys, tokens, and secrets | HashiCorp Vault or AWS KMS |
| **Token Lifecycle** | Issue, validate, refresh, and revoke tokens | JWT with short TTL (5-15min), refresh tokens |
| **Audit** | Record all agent actions for accountability | Structured event log (OpenTelemetry / ELK) |
| **Federation** | Cross-organization identity bridging | SAML/OIDC federation + SCIM provisioning |
| **Human Approval Gate** | Human-in-the-loop control for high-risk actions | Webhook approval flow with timeout |
| **Discovery** | How agents find and verify each other | Agent registry service / DNS-SD |

---

## Layer 3: Pattern (Composed Behaviors)

| Concept | What It Is | Build With |
|---------|-----------|------------|
| **Attestation** | Cryptographic proof of agent and model provenance | Verifiable Credentials (W3C VC) or TPM attestation |
| **Ephemeral Identity** | Short-lived, auto-expiring credentials for transient tasks | Short-lived JWT (1-5min TTL), auto-expire |
| **Delegated Identity** | On-behalf-of flows where agents act for humans or other agents | OAuth on-behalf-of (OBO) flow |
| **Continuous Verification** | Ongoing re-verification of identity and context (zero-trust applied) | Re-verify token + context every N seconds |
| **Scope Attenuation** | Delegated scope strictly narrower than delegator's permissions | Macaroon caveats or OAuth scope downscoping |

---

## How They Connect

### Core Layer Anchors Everything
- **Root of Trust anchors** both Agent Identity and Workload Identity via PKI/KMS chains
- **Agent Identity has_state** managed by Identity Lifecycle (CREATED → ACTIVE → REVOKED → DISSOLVED)
- **Workload Identity binds_to** Agent Identity at runtime (SPIFFE ID → Agent UUID)

### Core → Function: Identity Meets Operations
- **Agent Identity verified_by** Authentication (OIDC token exchange)
- **Agent Identity governed_by** Authorization (policy engine decides permissions)
- **Agent Identity monitored_by** Audit (every action logged with identity context)
- **Agent Identity registered_in** Discovery (registry tracks active agents)
- **Workload Identity stores_in** Credential Store (secrets secured in Vault/KMS)
- **Identity Lifecycle drives** Token Lifecycle (revoked identity → revoked tokens)

### Function Layer Orchestrates Security
- **Authentication enables** Authorization — you can't decide permissions without verifying identity first
- **Policy governs** both Authorization and Delegation (declarative rules control both)
- **Delegation constrained_by** Scope Boundary (can't delegate more than you have)
- **Credential Store manages** Token Lifecycle (issues, rotates, revokes tokens)
- **Federation extends** Discovery (agent registry spans organizations)
- **Human Approval Gate gates** both Authorization and Delegation (high-risk ops need approval)
- **Audit records** Human Approval Gate (every approval/denial logged)
- **Scope Boundary encoded_in** Token Lifecycle (scopes baked into JWT claims)

### Function → Pattern: Basic Operations → Advanced Behaviors
- **Authentication enables** Continuous Verification (re-verify every N seconds)
- **Delegation creates** Delegated Identity (OAuth on-behalf-of tokens)
- **Delegation requires** Scope Attenuation (child agents get narrower permissions)
- **Token Lifecycle issues** Ephemeral Identity (short-lived JWTs for transient tasks)
- **Credential Store proves** Attestation (cryptographic provenance from stored keys)
- **Authorization enforces** Scope Attenuation (policy engine blocks over-permissioned delegation)

### Pattern Layer Composes Complex Behaviors
- **Delegated Identity constrained_by** Scope Attenuation (always narrower than parent)
- **Ephemeral Identity requires** Continuous Verification (short TTL → aggressive re-checks)
- **Attestation feeds** Continuous Verification (provenance data informs trust decisions)
- **Delegated Identity often_uses** Ephemeral Identity (delegated tasks get short-lived tokens)

### Pattern → Core: Feedback Loops
- **Continuous Verification re-triggers** Authentication (periodic identity re-verification)
- **Scope Attenuation narrows** Scope Boundary (dynamic restriction during delegation)
- **Attestation validates** Agent Identity (provenance confirms identity claims)

---

## What's NOT Here (And Why)

- **Threats** → Separate STRIDE/OWASP threat model. This is architecture, not risk analysis.
- **Standards** → OAuth, SPIFFE, JWT, W3C VC are implementation choices, not architectural concepts.
- **Quality Attributes** → Resilience, elasticity, observability are requirements, not components.
- **Design Principles** → Zero trust, least privilege, defense-in-depth are applied to these components, not components themselves.

---

## Quick Start: What to Build First

### Phase 1: Core Identity (Week 1-2)
1. **Agent Identity Registry** — PostgreSQL table: `(agent_id UUID, public_key, oidc_client_id, state ENUM)`
2. **Root of Trust** — PKI root CA (StepCA) or cloud KMS key
3. **Identity Lifecycle** — State machine service with state transitions API

### Phase 2: Authentication & Authorization (Week 3-4)
4. **Authentication** — OIDC provider integration (Keycloak/Auth0)
5. **Authorization** — OPA policy engine + Cedar policy files
6. **Audit Log** — OpenTelemetry events → ELK stack

### Phase 3: Delegation & Tokens (Week 5-6)
7. **Token Lifecycle** — JWT issuer/validator service (15min access, 1hr refresh)
8. **Delegation** — OAuth 2.0 token exchange endpoint (RFC 8693)
9. **Scope Boundary** — OAuth scope registry + validation middleware

### Phase 4: Advanced Patterns (Week 7-8)
10. **Ephemeral Identity** — Short-lived JWT issuer (1-5min TTL)
11. **Continuous Verification** — Periodic re-authentication middleware
12. **Attestation** — W3C Verifiable Credentials issuer

### Phase 5: Cross-Org & HITL (As Needed)
13. **Discovery** — Agent registry REST API + DNS-SD
14. **Federation** — SAML/OIDC federation + SCIM
15. **Human Approval Gate** — Webhook approval flow with Slack/Teams integration

---

## Example: 3-Agent Delegation Chain

**Scenario:** User asks Orchestrator to analyze a dataset

1. **User → Human Approval Gate** → grants Delegated Identity to Orchestrator
2. **Orchestrator authenticates** (OIDC) → gets scoped JWT (read_data, write_results)
3. **Orchestrator delegates to Data Agent** → Scope Attenuation (read_data only)
4. **Data Agent gets Ephemeral Identity** (5min TTL)
5. **Data Agent authenticates to external DB** → Continuous Verification every 30s
6. **Data Agent delegates to Compute Agent** → further attenuation (compute_only)
7. **Compute Agent runs, returns result**
8. **All actions → Audit trail** with full delegation chain
9. **Ephemeral identities dissolve** → Identity Lifecycle moves to DISSOLVED

**Identity Plane Trace:**
```
Root of Trust (PKI)
  ↓ anchors
Agent Identity (Orchestrator UUID)
  ↓ verified_by
Authentication (OIDC token)
  ↓ enables
Authorization (read_data, write_results)
  ↓ creates
Delegated Identity (Data Agent)
  ↓ constrained_by
Scope Attenuation (read_data only)
  ↓ issues
Ephemeral Identity (5min JWT)
  ↓ requires
Continuous Verification (re-auth every 30s)
  ↓ records
Audit (full delegation chain logged)
```

---

**Built with:** Agent Identity Architecture v3
**License:** CC BY 4.0
**Feedback:** Open an issue or PR at [your-repo-here]
