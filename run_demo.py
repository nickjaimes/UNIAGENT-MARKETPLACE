#!/usr/bin/env python3
"""Vertical slice demo — multi-drone disaster-area inspection.

Runs the full thread: Marketplace discovery -> Reputation gateway ->
hire -> fly -> ExComm consistency check -> payment on verified sectors.

    python3 run_demo.py

Everything is simulated: no blockchain, no real drones, no real money.
See SLICE-STATUS.md for what is real and what is not.
"""
from slice.agents import build_agents
from slice.orchestrator import run_survey
from slice.registry import Registry


def main():
    registry = Registry()
    for card in build_agents():
        registry.register(card)
    result = run_survey(registry)
    assert result is not None
    assert len(result["conflicts"]) == 1, "expected exactly the bridge conflict"
    assert result["incident_map"]["sector-north"]["bridge_north"] == "standing"
    released = [l for l in result["ledger"] if l[3] == "released"]
    held = [l for l in result["ledger"] if l[3] == "held-escrow"]
    assert released and held, "expected both released and escrow-held payments"
    print("\nDEMO OK: conflict caught before payment; verified sectors "
          "paid; the escrow sector waits for its correction to clear.")


if __name__ == "__main__":
    main()
