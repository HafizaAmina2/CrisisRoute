"""Informed search: A*. Heuristic = straight-line time (admissible as traffic >= 1)."""
import heapq
from .world import SPEED, key

def astar(world, start, goal, beliefs, risk=6.0, use_heuristic=True):
    """Return (cost, path, expanded). Cost = travel minutes + risk * P(blocked)."""
    h = lambda n: world.dist(n, goal) / SPEED if use_heuristic else 0.0
    frontier, best, expanded = [(h(start), 0.0, start, [start])], {start: 0.0}, 0
    while frontier:
        _, g, node, path = heapq.heappop(frontier)
        if g > best[node]:
            continue
        if node == goal:
            return g, path, expanded
        expanded += 1
        for nxt in world.adj[node]:
            p = beliefs.get(key(node, nxt), 0.0)
            if p >= 1.0:          # confirmed blocked
                continue
            ng = g + world.minutes(node, nxt) + risk * p
            if ng < best.get(nxt, float("inf")):
                best[nxt] = ng
                heapq.heappush(frontier, (ng + h(nxt), ng, nxt, path + [nxt]))
    return float("inf"), [], expanded
