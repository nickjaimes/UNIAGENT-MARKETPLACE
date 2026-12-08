"""Verification Gateway (Project 2) — local trust decision.

The passport is evidence, not authority. The gateway checks the evidence
against THIS marketplace's policy and returns one of:
  ALLOW              -> hire with direct payment terms
  ALLOW_WITH_ESCROW  -> hire, but payment is held in escrow until verified
  DENY               -> do not hire

Policy (this marketplace, disaster-inspection work):
  - Direct payment: >= 50 completed tasks AND >= 3 distinct counterparties
    with evidence in the last 90 days.
  - Escrow: at least 1 completed task (some real evidence exists).
  - Deny: no successful evidence at all.
"""


def verify_passport(passport):
    if passport.tasks_completed >= 50 and passport.recent_counterparties >= 3:
        return "ALLOW", (
            f"{passport.tasks_completed} completed tasks, "
            f"{passport.recent_counterparties} recent counterparties, "
            f"{passport.platforms} platforms — direct payment terms."
        )
    if passport.tasks_completed >= 1:
        return "ALLOW_WITH_ESCROW", (
            f"Only {passport.tasks_completed} completed tasks on record — "
            "hire under escrow; payment releases on verified completion."
        )
    return "DENY", "No successful execution evidence in the passport."
