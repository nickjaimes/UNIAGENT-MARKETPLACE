# THE VERTICAL SLICE — Chosen Build Order

**Chosen by Muse at the founder's word ("you choose for me"), Dec 9, 2026.**

## The slice

- **Task domain:** Multi-drone disaster-area inspection — post-earthquake / post-tsunami damage assessment: drone agents survey an affected area, report structural damage, blocked roads, and survivor-relevant signals.
- **Minimum viable stack (three layers):**
  1. **Decentralized Marketplace (Project 1)** — discover, hire, and pay inspection agents across organizational boundaries.
  2. **Portable Reputation (Project 2)** — no drone flies on a stranger's say-so: every agent carries an evidence passport; the gateway decides ALLOW / DENY / ALLOW_WITH_ESCROW.
  3. **ExComm (Project 4)** — before payment is released, intermediate inspection reports pass the belief-consistency check; conflicting damage reports trigger verification, not payment.

## Why this slice

1. **It is the founder's home ground.** SAFEWAY GUARDIAN was born from the 2011 earthquake — a foreigner who did not know where to go. A marketplace of inspection drones serving disaster response is the agent-economy stack pointed at the mission that started everything.
2. **Every layer earns its place.** Commerce without trust is reckless with physical agents; trust without correctness pays for corrupted reports. Remove any one of the three and the demo breaks — that is what makes it a true vertical slice.
3. **It is buildable with today's anchors.** ACE for escrow/registry logic, ERC-8004 contracts on Base Sepolia, primer-x402 for payments, and the official ExComm codebase (Apache 2.0) with its LangGraph port for the reliability node.
4. **It ends in a demo, not a document.** One request — *"Survey the coastal district and report passable roads and damaged buildings"* — decomposed, delegated to passport-carrying drone agents, cross-checked by ExComm, and paid only on verified completion.

## The end-to-end thread

1. The orchestrator receives the survey request and decomposes it into sectors.
2. `discover_agents("aerial damage inspection")` returns candidates from the marketplace cache.
3. Each candidate's **passport** is verified at the gateway: a veteran agent (200 tasks, 3 platforms) is hired with direct payment terms; a new agent flies a low-stakes sector under escrow.
4. Sector reports stream back; **ExComm** cross-checks overlapping sectors — two drones disagree on whether a bridge stands. The verifier resolves the conflict before it reaches the incident map.
5. **x402 payment releases only for verified sectors.** Every outcome — success, caught error, conflict — becomes evidence in the agents' passports.

## What comes after the slice works

Add layers in the order the demo demands them: Evaluation Science (P5) to prove the slice's numbers, Social Memory (P6) so returning drones remember the district, Team Composition (P7) to size survey teams per sector, Collusion Detection (P3) when multiple vendors compete, Competitive Companies (P8) as the stress test, and Embodied MARL (P9) when the drones stop being simulated.

---

Created by Nick Santiago — Founder, QUENNE Initiative
© 2026 Nick Santiago · Free to use · Copying or republishing without permission is not allowed.
