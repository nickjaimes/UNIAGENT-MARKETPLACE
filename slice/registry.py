"""Marketplace Layer (Project 1) — off-chain capability cache.

In the full system this is PostgreSQL synchronized from ERC-8004 events.
Here it is an in-memory index with the same job: capability search over
registered agents. Discovery is NOT part of A2A — this is that layer.
"""


class Registry:
    def __init__(self):
        self._agents = {}

    def register(self, card):
        self._agents[card.agent_id] = card

    def discover(self, capability_query: str):
        """Return agents whose capabilities match the query words."""
        q = capability_query.lower().split()
        hits = []
        for card in self._agents.values():
            caps = " ".join(card.capabilities).lower()
            if all(word in caps for word in q):
                hits.append(card)
        return hits

    def inspect(self, agent_id: str):
        return self._agents.get(agent_id)
