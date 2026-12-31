import argparse
from statistics import mean
from rescue.world import World, key
from rescue.simulate import scenario, run

def evaluate(world, n=500):
    rows = {}
    for mode in ("baseline", "bayes_only", "full"):
        r = [run(world, *scenario(world, s), mode=mode) for s in range(n)]
        rows[mode] = {"weighted score": mean(x["weighted"] for x in r),
                      "people rescued": mean(x["people"] for x in r),
                      "mean arrival (min)": mean(t for x in r for t in x["times"]),
                      "blocked roads hit": mean(x["dead_ends"] for x in r),
                      "finish time (min)": mean(x["finish"] for x in r)}
    out = [f"Scenarios: {n} (seeds 0-{n-1})", "| metric | baseline | Bayes+A*, greedy | full |", "|---|---|---|---|"]
    out += [f"| {m} | {rows["baseline"][m]:.2f} | {rows["bayes_only"][m]:.2f} | {rows['full'][m]:.2f} |" for m in rows["full"]]
    return "\n".join(out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Campus rescue dispatcher")
    ap.add_argument("command", choices=["demo", "evaluate"])
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--block", nargs=2, action="append", default=[], metavar=("A", "B"))
    a = ap.parse_args()
    w = World()
    if a.command == "evaluate":
        print(evaluate(w))
    else:
        blocked, reports = scenario(w, a.seed)
        for x, y in a.block:
            if key(x, y) not in w.prior:
                ap.error(f"no road {x}-{y}")
            blocked.add(key(x, y)); reports[key(x, y)] = True
        log = []
        s = run(w, blocked, reports, log=log)
        print("\n".join(log))
        print(f"Rescued {s['people']} people, finished at t={s['finish']:.1f} min")
