"""CSP: variables = teams, domains = incidents or None.
Constraints: one team per incident per wave; people carried <= capacity; reachable.
Solved by backtracking with branch-and-bound on a utility value."""

def utility(incident, capacity, minutes):
    return incident["severity"] * min(capacity, incident["people"]) / (1 + minutes / 5)

def allocate(teams, incidents, cost):
    """cost[(team_index, incident_index)] = estimated minutes. Returns {team: incident}."""
    value = {(t, i): utility(incidents[i], teams[t]["capacity"], m)
             for (t, i), m in cost.items()
             if m != float("inf") and incidents[i]["people"] > 0}
    bound = [max([v for (t, _), v in value.items() if t == k], default=0) for k in range(len(teams))]
    best = [-1.0, {}]
    def backtrack(t, used, total, chosen):
        if total + sum(bound[t:]) <= best[0]:
            return
        if t == len(teams):
            best[0], best[1] = total, dict(chosen)
            return
        for i in range(len(incidents)):
            if i not in used and (t, i) in value:
                chosen[t] = i
                backtrack(t + 1, used | {i}, total + value[t, i], chosen)
                del chosen[t]
        backtrack(t + 1, used, total, chosen)
    backtrack(0, frozenset(), 0.0, {})
    return best[1]
