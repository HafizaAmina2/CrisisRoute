"""SimPy simulation. Teams drive, discover blocked roads, and replan.
mode: 'full' (Bayes + A* + CSP) or 'baseline' (nearest team, shortest-time route, ignores reports)."""
import random
import simpy
from .world import key
from .search import astar
from .beliefs import update
from .allocate import allocate

def scenario(world, seed):
    rng = random.Random(seed)
    blocked = {e for e, p in world.prior.items() if rng.random() < p}
    reports = {e: rng.random() < (0.90 if e in blocked else 0.15) for e in world.prior}
    return blocked, reports

def greedy(teams, incidents, cost):
    chosen, used = {}, set()
    for (t, i), m in sorted(cost.items(), key=lambda kv: kv[1]):
        if t not in chosen and i not in used and incidents[i]["people"] > 0 and m != float("inf"):
            chosen[t] = i; used.add(i)
    return chosen

def run(world, blocked, reports, mode="full", log=None):
    bayes, csp = mode != "baseline", mode == "full"
    beliefs = {e: update(p, reports[e]) for e, p in world.prior.items()} if bayes else {}
    risk = 6.0 if bayes else 0.0
    incidents = [dict(i) for i in world.incidents]
    env = simpy.Environment()
    stats = {"weighted": 0.0, "people": 0, "dead_ends": 0, "times": []}
    say = log.append if log is not None else (lambda s: None)

    def drive(name, start, goal):
        node = start
        while node != goal:
            _, path, _ = astar(world, node, goal, beliefs, risk)
            if not path:
                return False
            nxt = path[1]
            if key(node, nxt) in blocked:
                beliefs[key(node, nxt)] = 1.0
                stats["dead_ends"] += 1
                say(f"t={env.now:5.1f} {name}: {node}-{nxt} is BLOCKED, replanning")
                yield env.timeout(1.0)
                continue
            yield env.timeout(world.minutes(node, nxt))
            node = nxt
        return True

    def mission(t, i):
        team, inc = world.teams[t], incidents[i]
        if not (yield env.process(drive(team["name"], "Base", inc["at"]))):
            # turn back along the known-open network
            say(f"t={env.now:5.1f} {team['name']}: {inc['at']} unreachable")
            inc["people"] = 0
            return
        n = min(team["capacity"], inc["people"])
        inc["people"] -= n
        stats["people"] += n
        stats["weighted"] += n * inc["severity"] / (1 + env.now / 10)
        stats["times"].append(env.now)
        say(f"t={env.now:5.1f} {team['name']}: picked up {n} at {inc['at']}")
        yield env.process(drive(team["name"], inc["at"], "Base"))

    def dispatcher():
        while any(i["people"] > 0 for i in incidents):
            cost = {(t, i): astar(world, "Base", inc["at"], beliefs, risk)[0]
                    for t in range(len(world.teams)) for i, inc in enumerate(incidents)}
            plan = (allocate if csp else greedy)(world.teams, incidents, cost)
            if not plan:
                break
            for t, i in plan.items():
                _, path, _ = astar(world, "Base", incidents[i]["at"], beliefs, risk)
                say(f"t={env.now:5.1f} DISPATCH {world.teams[t]['name']} -> {incidents[i]['at']} via {' > '.join(path)}")
            yield env.all_of([env.process(mission(t, i)) for t, i in plan.items()])

    env.process(dispatcher())
    env.run()
    stats["finish"] = env.now
    return stats
