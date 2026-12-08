"""Orchestrator (Project 1) — the ReAct loop of the vertical slice.

Request in -> decompose into sectors -> discover agents -> inspect
passports -> gateway decision -> hire -> fly -> ExComm consistency check
-> simulated x402 payment released ONLY for verified sectors -> incident
map out. Payments for escrow agents are held until their sectors verify.
"""
from . import agents as agent_mod
from .excomm_lite import check_consistency
from .gateway import verify_passport

PRICE_PER_SECTOR = 25.00  # simulated USDC


class Ledger:
    """Simulated x402 settlement. A line is 'released' or 'held-escrow'."""

    def __init__(self):
        self.lines = []

    def pay(self, agent_id, sector, terms, verified):
        if terms == "ALLOW_WITH_ESCROW" and not verified:
            status = "held-escrow"
        elif verified:
            status = "released"
        else:
            status = "withheld-unverified"
        self.lines.append((agent_id, sector, PRICE_PER_SECTOR, status))
        return status


def run_survey(registry, log=print):
    log("REQUEST: 'Survey the coastal district — report passable roads "
        "and damaged buildings.'")
    sectors = ["sector-north", "sector-central", "sector-south"]
    log(f"DECOMPOSE: {len(sectors)} sectors -> {sectors}")

    candidates = registry.discover("aerial damage inspection")
    log(f"DISCOVER: {len(candidates)} agents offer 'aerial damage inspection'")

    hired = {}   # agent_id -> terms
    for card in candidates:
        decision, why = verify_passport(card.passport)
        log(f"GATEWAY: {card.name}: {decision} — {why}")
        if decision != "DENY":
            hired[card.agent_id] = decision
    if not hired:
        log("ABORT: no agent passed the gateway.")
        return None

    # Assign sectors: veteran takes north+central, newcomer takes south,
    # and BOTH overlap on sector-north (the cross-check ExComm needs).
    assignments = {"skyward-1": ["sector-north", "sector-central"],
                   "kite-2": ["sector-north", "sector-south"]}
    reports = []
    for agent_id, agent_sectors in assignments.items():
        if agent_id not in hired:
            continue
        for sector in agent_sectors:
            rep = agent_mod.fly(agent_id, sector)
            reports.append(rep)
            log(f"FLY: {agent_id} -> {sector}: {rep.facts}")

    conflicts, corrections = check_consistency(reports, agent_mod.GROUND_TRUTH)
    for sector, claim, values in conflicts:
        log(f"EXCOMM CONFLICT: {sector} / {claim}: {values}")
    for corr in corrections:
        log(f"EXCOMM: {corr['note']}")

    # Build the incident map from reports, with verified values winning.
    incident_map = {}
    for rep in reports:
        incident_map.setdefault(rep.sector, {}).update(rep.facts)
    conflicted = {(c['sector'], c['claim']) for c in corrections}
    for corr in corrections:
        incident_map[corr["sector"]][corr["claim"]] = corr["resolved_value"]

    # Payment: a sector is verified if none of its claims conflicted, or
    # the conflict was resolved by the verifier. Escrow agents are paid
    # only for sectors whose reports needed no correction against them.
    ledger = Ledger()
    corrected_agents = set()
    for corr in corrections:
        for aid, val in corr["values"].items():
            if val != corr["resolved_value"]:
                corrected_agents.add((aid, corr["sector"]))
    for agent_id, agent_sectors in assignments.items():
        if agent_id not in hired:
            continue
        for sector in agent_sectors:
            verified = (agent_id, sector) not in corrected_agents
            status = ledger.pay(agent_id, sector, hired[agent_id], verified)
            log(f"PAYMENT (x402, simulated): {agent_id} / {sector}: "
                f"${PRICE_PER_SECTOR:.2f} -> {status}")

    log(f"INCIDENT MAP: {incident_map}")
    return {"incident_map": incident_map, "ledger": ledger.lines,
            "conflicts": conflicts, "corrections": corrections}
