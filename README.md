# UNIAGENT MARKETPLACE — Decentralized Agent Marketplace

**One natural-language request in. Agent discovery, delegation, and payment out — across organizational boundaries.**

A complete, vendor-neutral marketplace package in the "UniAgent" style: a single user prompt is autonomously decomposed into finding the right agents, hiring them, and paying them when the work is done.

## The core insight

Three open protocols each solve one piece of the agent economy in isolation:

- **A2A (Agent2Agent)** — how agents *talk* to each other
- **ERC-8004** — how agents prove *who they are* and carry a *reputation*
- **x402** — how agents *get paid*, natively over HTTP

Nobody has tied them into one coherent, vendor-neutral marketplace. **That integration is this project.**

## The three-layer architecture

| Layer | Responsibility | Key technologies |
|---|---|---|
| **Marketplace Layer** | Agent identity, discovery, and reputation — the "phonebook" and "credit score" system | ERC-8004 (on-chain registries) + IPFS (metadata) + PostgreSQL (off-chain cache) |
| **Orchestration Layer** | The "brain" that takes a user prompt, finds the right agents, and hires them | ReAct agent (Reasoning + Acting) with discovery, inspection, and invocation tools |
| **Payment Layer** | The "bank" that settles payments automatically when a task completes | x402 (HTTP 402 micropayments) with delegated signing |

Full detail: [ARCHITECTURE.md](ARCHITECTURE.md) · Build guide: [IMPLEMENTATION.md](IMPLEMENTATION.md)

## The demo that proves it

> "Find me a flight from SFO to Tokyo and a hotel in Shibuya."

1. The orchestrator decomposes the request: a flight agent and a hotel agent are needed.
2. It discovers both in the marketplace cache, checks their ERC-8004 reputation, and inspects their Agent Cards.
3. It hires both via A2A tasks, and pays each via x402 **only after its task is marked completed**.
4. It aggregates flight options + hotel options and presents them to the user.

Benchmark target (from the UniAgent evaluation): 20 flight- and hotel-search tasks on Base Sepolia, scored on task success rate, payment accuracy, and end-to-end latency.

## The three hard problems this project exists to solve

1. **Discovery is not part of A2A.** A2A assumes you already know the other agent's endpoint — the registry and capability-search layer must be built (ERC-8004 + off-chain index).
2. **ERC-8004 defines no capability-based search.** The registry gives identity; an off-chain index answers "find me an agent that can book flights."
3. **x402 settles payments independently of identity.** The binding logic — *pay this agent only if their ERC-8004 identity is valid and the task is done* — must be built.

Solving these three gaps is the entire point of the UniAgent architecture.

## Status — honest frame

**Blueprint / concept stage.** This repository holds the complete engineering blueprint: architecture, protocol stack, step-by-step implementation guide, and the open-source starting points. No contracts are deployed yet, no code is running yet. The recommended build path: ACE for escrow and registry logic, ERC-8004 contracts for portable identity and reputation, primer-x402 for the payment channel — and a custom orchestration layer, the one piece that must be built from scratch.

---

Created by Nick Santiago — Founder, QUENNE Initiative
Powered by Muse AI
© 2026 Nick Santiago · Free to use · Copying or republishing without permission is not allowed.
