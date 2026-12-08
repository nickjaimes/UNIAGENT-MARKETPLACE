# IMPLEMENTATION GUIDE — Step by Step

## Step 1 — Set up the Marketplace Layer (ERC-8004 + cache)

Deploy the ERC-8004 registries on **Base Sepolia** (the reference testnet for this standard). Use existing open-source contracts to save time.

**Reference contracts:**

- `hedera-dev/erc-8004-contracts` and `nirholas/erc-8004-contracts` — Identity and Reputation registry implementations.
- `questflowai/erc-8004-contract` — all three registries, including Validation.

**Critical off-chain cache:** PostgreSQL, synchronized via blockchain event webhooks. When a Registration or Staking event fires, a webhook fetches the metadata from IPFS and updates the cache. Reading the chain on every request is too slow and costly — the cache is essential for performance, and it backs capability search.

**Agent registration flow:**

1. Developer deploys an A2A agent.
2. Uploads its Agent Card (JSON) to IPFS.
3. Mints an ERC-8004 Identity token with the `agentURI` set to the IPFS CID.
4. (Optional) Stakes a deposit for trust.

## Step 2 — Build the Orchestration Layer (ReAct agent)

This is the "UniAgent" itself — an LLM-driven ReAct agent with three tools:

- `discover_agents(capability_query)` — queries the off-chain cache (backed by ERC-8004 reputation data) for agents matching a skill.
- `inspect_agent(agent_id)` — fetches the full Agent Card and reputation score before hiring.
- `invoke_agent(agent_id, task_payload)` — sends an A2A Task to the agent's endpoint and handles the lifecycle (polling or streaming).

A typical loop: Reason (flight + hotel needed) → Act (discover flight agents) → Observe (reputation 4.8, route supported) → Act (invoke with `{route: "SFO-NRT"}`) → Reason (now the hotel) → …

## Step 3 — Integrate the Payment Layer (x402 with delegated signing)

The hardest part is binding payment to identity. x402 settles payments independently of ERC-8004, so an integration point must verify the agent's registry entry before authorizing payment.

**Delegated signing pattern** — the orchestrator never holds the user's private key:

1. The user delegates a limited spending allowance to the orchestrator (e.g., via an ERC-7710 delegation or a session key).
2. When the orchestrator hires an agent, it uses this delegated authority to sign the x402 payment payload.
3. The payment is released only if the agent's ERC-8004 identity is verified and the task is marked completed.

**x402 quickstart libraries:**

- **Python:** `primer-x402` provides a `create_signer` and a Flask integration. Flow: `client.get('/api/premium')` → assert `response.status_code == 402` → sign and retry.
- **Dart/Flutter:** `x402` package with `EvmSigner` for Base Sepolia.

## Step 4 — Build the end-to-end demo (flight + hotel search)

The UniAgent paper evaluates exactly this: **20 flight- and hotel-search tasks on Base Sepolia.** This is the target benchmark.

**Demo scenario:**

1. User says: "Find me a flight from SFO to Tokyo and a hotel in Shibuya."
2. Orchestrator uses `discover_agents` to find a flight agent and a hotel agent.
3. It hires both via A2A, paying each via x402 upon successful task completion.
4. It aggregates the results (flight options + hotel options) and presents them to the user.

**Success metrics:**

- **Task Success Rate** — did the orchestrator correctly decompose the request and hire the right agents?
- **Payment Accuracy** — was payment released only after the task was completed?
- **Latency** — how long does the full discovery → delegation → payment cycle take?

---

## Open-source starting points (don't build everything from zero)

- **Agent Capability Exchange (ACE)** — a Python package providing identity, currency, escrow, discovery, registry, and gossip protocol: everything agents need to transact with trust. Includes an escrow mechanism where funds are locked until delivery is confirmed. The closest thing to a ready-made marketplace backend.
- **AgentBazaar (`agentmarket`)** — a Git-native, zero-cost, decentralized agent gig marketplace. Tasks and ledgers are plain files in a Git repo. ED25519 keypairs for identity.
- **`agent-task-market`** — a decentralized task marketplace using USDC on Base Mainnet, with CLI and Forge scripts for task creation.
- **`@clawmarket/sdk`** — an NPM SDK for posting bounties and watching for jobs, with built-in LLM inference.

**Recommended path:** use **ACE** for the escrow and registry logic, plug in **ERC-8004** contracts for portable identity and reputation, and use **primer-x402** for the payment channel. The orchestration layer is the only piece that truly needs to be built custom.

---

Created by Nick Santiago — Founder, QUENNE Initiative
© 2026 Nick Santiago · Free to use · Copying or republishing without permission is not allowed.
