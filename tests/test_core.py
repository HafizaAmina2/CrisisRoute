import networkx as nx
from rescue.world import World, key
from rescue.search import astar
from rescue.beliefs import update
from rescue.allocate import allocate
from rescue.simulate import run

w = World()

def test_bayes():
    assert update(0.2, True) > 0.2 > update(0.2, False)

def test_astar_is_optimal_against_networkx():
    g = nx.Graph()
    for a, b in w.prior:
        g.add_edge(a, b, t=w.minutes(a, b))
    for a in w.pos:
        for b in w.pos:
            assert abs(astar(w, a, b, {})[0] - nx.dijkstra_path_length(g, a, b, "t")) < 1e-9

def test_confirmed_block_is_avoided():
    path = astar(w, "Base", "Library", {key("Gate", "Library"): 1.0})[1]
    assert ("Gate", "Library") not in zip(path, path[1:])

def test_allocation_has_no_duplicates():
    cost = {(t, i): 3.0 for t in range(3) for i in range(5)}
    plan = allocate(w.teams, w.incidents, cost)
    assert len(set(plan.values())) == len(plan) == 3

def test_isolated_base_terminates():
    blocked = {key("Base", "Gate"), key("Base", "Admin")}
    s = run(w, blocked, {e: e in blocked for e in w.prior})
    assert s["people"] == 0
