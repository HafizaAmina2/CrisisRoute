"""Environment: road graph. PEAS is described in README.md."""
import json, math
SPEED = 100.0  # metres per minute

def key(a, b):
    return tuple(sorted((a, b)))

class World:
    def __init__(self, path="data/campus.json"):
        d = json.load(open(path))
        self.pos, self.teams, self.incidents = d["nodes"], d["teams"], d["incidents"]
        self.adj = {n: [] for n in self.pos}
        self.traffic, self.prior = {}, {}
        for a, b, traffic, p in d["roads"]:
            self.adj[a].append(b); self.adj[b].append(a)
            self.traffic[key(a, b)], self.prior[key(a, b)] = traffic, p

    def dist(self, a, b):
        return math.dist(self.pos[a], self.pos[b])

    def minutes(self, a, b):
        return self.dist(a, b) / SPEED * self.traffic[key(a, b)]
