"""Simulated drone inspection agents.

Three agents, three stories:
- SKYWARD-1  : a veteran. 200 tasks across 3 platforms -> ALLOW.
- KITE-2     : a newcomer. 4 tasks, thin evidence -> ALLOW_WITH_ESCROW.
- ROGUE-3    : no successful evidence at all -> DENY (never flies).

The scenario's one planted error: KITE-2 misreads the north bridge as
"collapsed" (sensor glare). SKYWARD-1 reports it "standing" — which the
ground truth confirms. ExComm must catch the conflict before payment.
"""
from .models import AgentCard, EvidenceEntry, Passport, SectorReport


def _entries(n_success, counterparties, platforms, age=10):
    out = []
    for i in range(n_success):
        out.append(EvidenceEntry(
            task=f"inspection-{i}",
            outcome="success",
            counterparty=counterparties[i % len(counterparties)],
            platform=platforms[i % len(platforms)],
            age_days=age + (i % 30),
        ))
    return out


def build_agents():
    skyward = AgentCard(
        agent_id="skyward-1", name="SKYWARD-1 (veteran survey drone)",
        capabilities=["aerial damage inspection", "road passability survey"],
        endpoint="sim://skyward-1",
        passport=Passport("skyward-1", _entries(
            200,
            ["city-office", "rescue-ngo", "prefecture", "port-authority", "rail-co"],
            ["marketplace-a", "marketplace-b", "direct"],
        )),
    )
    kite = AgentCard(
        agent_id="kite-2", name="KITE-2 (new survey drone)",
        capabilities=["aerial damage inspection"],
        endpoint="sim://kite-2",
        passport=Passport("kite-2", _entries(4, ["city-office"], ["marketplace-a"])),
    )
    rogue = AgentCard(
        agent_id="rogue-3", name="ROGUE-3 (unproven)",
        capabilities=["aerial damage inspection"],
        endpoint="sim://rogue-3",
        passport=Passport("rogue-3", []),
    )
    return [skyward, kite, rogue]


# What each hired agent reports per sector. KITE-2's bridge error is planted.
REPORTS = {
    "skyward-1": {
        "sector-north": {"bridge_north": "standing", "road_coastal": "passable",
                          "buildings_damaged": 2},
        "sector-central": {"road_main": "blocked", "buildings_damaged": 7},
    },
    "kite-2": {
        "sector-north": {"bridge_north": "collapsed", "road_coastal": "passable",
                          "buildings_damaged": 2},
        "sector-south": {"road_coastal": "blocked", "buildings_damaged": 4},
    },
}

GROUND_TRUTH = {
    "sector-north": {"bridge_north": "standing", "road_coastal": "passable",
                      "buildings_damaged": 2},
    "sector-central": {"road_main": "blocked", "buildings_damaged": 7},
    "sector-south": {"road_coastal": "blocked", "buildings_damaged": 4},
}


def fly(agent_id, sector):
    facts = REPORTS[agent_id][sector]
    return SectorReport(sector=sector, agent_id=agent_id, facts=dict(facts))
