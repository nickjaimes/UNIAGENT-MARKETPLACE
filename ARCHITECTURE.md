# ARCHITECTURE — The UniAgent Model

A clean separation of concerns in three layers. Each layer owns one job; the protocols meet at well-defined seams.

## Layer 1 — Marketplace Layer (identity, discovery, reputation)

The "phonebook" and "credit score" system.

- **ERC-8004 on-chain registries** — the trustless source of truth (see Protocol Stack below).
- **IPFS** — agent metadata storage; the on-chain token points at it.
- **PostgreSQL off-chain cache** — reading the blockchain on every request is too slow and costly. The cache is synchronized via blockchain event webhooks: when a Registration or Staking event fires, a webhook fetches the metadata from IPFS and updates the cache. **This cache is essential for performance, and it is where capability search lives** — ERC-8004 itself defines no "find an agent that can book flights" query.

### Agent registration flow

1. Developer deploys an A2A agent.
2. Developer uploads its Agent Card (JSON) to IPFS.
3. Developer mints an ERC-8004 Identity token with the `agentURI` set to the IPFS CID.
4. (Optional) Developer stakes a deposit for trust.

## Layer 2 — Orchestration Layer (the brain)

The "UniAgent" itself — an LLM-driven agent using the **ReAct (Reasoning + Acting)** pattern, given exactly three tools:

| Tool | Job |
|---|---|
| `discover_agents(capability_query)` | Query the off-chain cache (backed by ERC-8004 reputation data) to find agents matching a skill |
| `inspect_agent(agent_id)` | Fetch the full Agent Card and reputation score before hiring |
| `invoke_agent(agent_id, task_payload)` | Send an A2A Task to the agent's endpoint and handle its lifecycle (polling or streaming) |

### A typical ReAct loop — "Book me a flight to Tokyo and a hotel"

1. **Reason:** I need a flight agent and a hotel agent.
2. **Act:** `discover_agents("flight booking")` → returns `flight-agent-1`.
3. **Observe:** The agent has a reputation score of 4.8 and supports the required route.
4. **Act:** `invoke_agent("flight-agent-1", {route: "SFO-NRT"})` → returns a task ID.
5. **Reason:** Now I need a hotel. …and so on.

## Layer 3 — Payment Layer (the bank)

- **x402** settles payments automatically when a task completes (see Protocol Stack below).
- **Delegated signing** binds payment to identity — the hardest integration point, because x402 settles independently of ERC-8004. The binding logic must verify the agent's registry entry **before** authorizing payment, and release funds **only** when the task is marked completed.

### Delegated signing pattern

The orchestrator never holds the user's private key.

1. The user delegates a limited spending allowance to the orchestrator (e.g., via an ERC-7710 delegation or a session key).
2. When the orchestrator hires an agent, it uses this delegated authority to sign the x402 payment payload.
3. The payment is released only if the agent's ERC-8004 identity is verified **and** the task is marked completed.

---

## The Protocol Stack — what each piece does

### 1. ERC-8004 — the trustless identity layer (foundation)

Three on-chain registries:

- **Identity Registry** — mints an ERC-721 token (an "AgentID") for each agent. The token's `agentURI` points to a JSON file on IPFS containing the agent's name, description, and service endpoints.
- **Reputation Registry** — a stream of client feedback events. Each event has a tag (e.g., "quality," "safety") and a numeric score, building a portable credit profile.
- **Validation Registry** — independent validators score an agent (0–100) on a specific dimension, providing a "skill certification report."

### 2. A2A (Agent2Agent) — the communication layer

How agents talk to each other. It is explicitly **not** a discovery protocol — it assumes the other agent's endpoint is already known.

- **Agent Card** — a JSON metadata document at a well-known path advertising the agent's skills, security schemes, and supported interfaces.
- **Task Lifecycle** — a stateful object moving through states like `working`, `input-required`, `completed`, and `failed`, giving the orchestrator deterministic handling logic.

### 3. x402 — the payment layer

Revives the HTTP **402 Payment Required** status code as a native micropayment channel. Blockchain-agnostic; works with stablecoins like USDC on Base or Solana.

**Flow:** client requests a resource → server returns **402** with payment instructions → client pays and retries with proof → server releases the resource.

---

## The integration gaps (why this project exists)

1. Discovery is not part of A2A → build the registry + capability-search layer (ERC-8004 + cache).
2. ERC-8004 defines no capability-based search → build the off-chain index over the registry.
3. x402 settles independently of identity → build the binding: *valid ERC-8004 identity + completed task = payment released.*

---

Created by Nick Santiago — Founder, QUENNE Initiative
© 2026 Nick Santiago · Free to use · Copying or republishing without permission is not allowed.
