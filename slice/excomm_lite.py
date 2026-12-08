"""ExComm (Project 4), lite — Online Belief Consistency for the slice.

Solver agents surveying overlapping sectors expose fact sheets. This module:
  1. detects cross-agent factual conflicts (conflicting beliefs),
  2. asks the verifier (the only component with external grounding — in
     this simulation, the scenario's ground truth) to resolve each one,
  3. returns corrections as SOFT updates: appended suggestions with a
     veracity caveat, never overwrites of an agent's own report.

Returns (conflicts, corrections) where each correction is a dict:
  {sector, claim, values: {agent_id: value}, resolved_value, note}
"""


def check_consistency(reports, ground_truth):
    """reports: list[SectorReport]; ground_truth: {sector: {claim: value}}"""
    conflicts = []
    corrections = []
    # group claims by (sector, claim) -> {agent_id: value}
    seen = {}
    for rep in reports:
        for claim, value in rep.facts.items():
            seen.setdefault((rep.sector, claim), {})[rep.agent_id] = value
    for (sector, claim), values in sorted(seen.items()):
        if len(set(values.values())) > 1:
            resolved = ground_truth.get(sector, {}).get(claim)
            conflicts.append((sector, claim, values))
            corrections.append({
                "sector": sector,
                "claim": claim,
                "values": values,
                "resolved_value": resolved,
                "note": (
                    "SOFT UPDATE (suggestion, not overwrite): verifier "
                    f"grounding indicates {claim} = {resolved!r} in "
                    f"{sector}. Agents keep their original reports; the "
                    "incident map uses the verified value."
                ),
            })
    return conflicts, corrections
