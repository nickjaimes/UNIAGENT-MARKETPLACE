# BUILD PATH — From Simulation to Testnet

Verified by deep research, Dec 9, 2026. Every anchor below was checked against its live source. Where the original blueprint was wrong, the correction is stated plainly — a productive repo tells the truth about its own map.

## Corrections to the blueprint

1. **No ERC-8004 deployment is needed.** The official contracts (github.com/erc-8004/erc-8004-contracts, CC0) are already deployed on Base Sepolia (chain 84532): Identity Registry `0x8004A818BFB912233c491871b3d84c89A494BD9e`, Reputation Registry `0x8004B663056A597Dffe9eCcC1965A193B7388713`. The slice only calls `register(agentURI)`.
2. **Do NOT build on the Validation Registry.** It is not in the official deployment list and is under a TEE rework.
3. **questflowai/erc-8004-contract (singular) is stale** — one commit, targets the deprecated Base Goerli testnet. The plural repos under questflowai / hedera-dev / nirholas are forks with their own or outdated deployment claims. The official repo is the anchor.
4. **ACE is a simulation harness, not settlement.** agent-capability-exchange v0.1.1 (PyPI, MIT) provides Ed25519 `aid:` identity, a SKILL.md capability registry, and an 8-state transaction machine — but its escrow settles in a local virtual currency (AGC), not USDC or anything on-chain. Its roadmap phases 2–4 (distributed escrow, reputation) are not done. Use it for phase-1 simulation only. (Beware the name collision: ace-sdk / aceprotocol.org is an unrelated project.)
5. **ATEP compliance is our own glue.** ATEP is a real IETF draft (draft-stone-atep-01, Ed25519 over canonical body, trust computed from append-only logs) — but neither ai-iq-passport nor agent-rating-protocol claims ATEP compliance. The adapter is net-new code we write.
6. **x402 settles before work is seen.** The standard `exact` flow pays on the signed authorization, before the result exists. "Pay only on verified completion" — the heart of this slice — therefore needs an escrow-style flow around x402, or post-hoc reputation consequences. This is the slice's core design decision, and the simulation already models it (the held-escrow line).

## Verified anchors

| Piece | What was verified | State |
|---|---|---|
| ERC-8004 | Draft EIP (2025-08-13); official contracts live on Base Sepolia | Use official repo only |
| ACE | PyPI agent-capability-exchange v0.1.1 (2026-03-29), MIT, Python 3.11+ | Simulation harness |
| ai-iq-passport | PyPI v0.4.0 (2026-04-01), MIT — Ed25519, append-only log, FSRS skill decay 1%/week after 30 days, A2A/MCP export | Real; its A2A export is pre-1.0 shape and won't validate as A2A 1.0 |
| agent-rating-protocol | GitHub alexfleetcommander/agent-rating-protocol; PyPI v0.3.1, Apache-2.0, stdlib-only — W3C VC Portable Reputation Bundles, Merkle proofs, multi-oracle median consensus, metric rotation | Real; self-declared unaudited, ZKP module is a placeholder |
| x402 | v2 is current (PAYMENT-REQUIRED / PAYMENT-SIGNATURE headers); official Python package `x402` v2.30.0 on PyPI; Base Sepolia USDC `0x036CbD53842c5426634e7929541eC2318f3dCF7e`; public facilitator at x402.org (no signup) | Prefer official x402 over primer-x402 (primer is real but changed shape across versions — pin if used) |
| ExComm | github.com/woominsong/ExComm, Apache-2.0 — executor.py, consistency.py, framework_ports/ (LangGraph + smolagents); ablations exactly `--no-diversify`, `--hard-update`, `--no-verifier` | Real but young (created 2026-12-04, 1 commit); it has no payment API — the pre-payment gate is our adapter around its conflict output |
| A2A | Spec 1.0.0, Linux Foundation — card at `/.well-known/agent-card.json`, JWS-signed cards, states SUBMITTED → WORKING → COMPLETED/FAILED/CANCELED/REJECTED | v1.0 breaks from 0.3; build on 1.0 |

## The build sequence

1. **Simulated drone-inspection domain** — ✅ DONE (see SLICE-STATUS.md; `python3 run_demo.py`).
2. **A2A 1.0 skeleton** — agent cards in the 1.0 shape at the well-known path.
3. **ExComm gate locally** — first reproduce the AIME 2024 baseline with a small `--max-samples`, then wrap its conflict output as the pre-payment check.
4. **Reputation evidence** — ai-iq-passport for the evidence log + agent-rating-protocol for ratings; define our ATEP-shaped JSON and PRB export.
5. **ERC-8004 registration on Base Sepolia** — `register(agentURI)`; feedback anchored to the passport hash.
6. **x402 testnet settlement** — with the escrow decision from Correction 6 implemented.
7. **End-to-end demo** — the simulated thread, now on testnet rails.

## Risks and costs

- **Version skew** is the main enemy: A2A 0.3 vs 1.0, x402 v1 vs v2, old vs upgradeable ERC-8004. Pin everything.
- **Three identities per agent** (ERC-721/ECDSA, Ed25519 `aid:`, did:web) must be bound by attestation in the registration file.
- **Costs:** testnet is $0 — CDP faucet (up to 0.1 ETH / 24h) and Circle's faucet for Base Sepolia test USDC. The only real cost in the whole build is model inference for ExComm.

---

Created by Nick Santiago — Founder, QUENNE Initiative
© 2026 Nick Santiago · Free to use · Copying or republishing without permission is not allowed.
