"""Core data models for the vertical slice.

Simplified, honest stand-ins for the blueprint's real components:
- AgentCard  ~ the A2A Agent Card (Project 1)
- Passport   ~ the ATEP evidence bundle (Project 2): append-only execution
               log entries, each signed by the counterparty in the real
               system; here a plain record, because this is a simulation.
- SectorReport ~ one drone agent's inspection result for one sector.
"""
from dataclasses import dataclass, field


@dataclass
class EvidenceEntry:
    task: str
    outcome: str            # "success" | "failure" | "error_caught"
    counterparty: str
    platform: str
    age_days: int           # how long ago (for recency checks)


@dataclass
class Passport:
    agent_id: str
    entries: list = field(default_factory=list)   # append-only in spirit

    @property
    def tasks_completed(self) -> int:
        return sum(1 for e in self.entries if e.outcome == "success")

    @property
    def distinct_counterparties(self) -> int:
        return len({e.counterparty for e in self.entries})

    @property
    def platforms(self) -> int:
        return len({e.platform for e in self.entries})

    @property
    def recent_counterparties(self) -> int:
        """Distinct counterparties with evidence in the last 90 days."""
        return len({e.counterparty for e in self.entries if e.age_days <= 90})


@dataclass
class AgentCard:
    agent_id: str
    name: str
    capabilities: list          # e.g. ["aerial damage inspection"]
    endpoint: str               # simulated
    passport: Passport


@dataclass
class SectorReport:
    sector: str
    agent_id: str
    facts: dict                 # fact_sheet: claim -> value
    # e.g. {"bridge_north": "standing", "road_coastal": "blocked",
    #       "buildings_damaged": 3}
