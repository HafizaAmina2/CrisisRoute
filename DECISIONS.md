# Decisions
| Decision | Why | Alternative and trade-off |
|---|---|---|
| Own A* | explainable in viva | NetworkX: less code, hides the algorithm (used only to test) |
| cost = minutes + 6 x P(blocked) | trades speed against risk | 6 is a hand-picked penalty, not tuned |
| Remove only confirmed blocks | reports can be wrong | thresholding could cut off reachable people |
| Own backtracking CSP | 3 teams, 5 incidents is small | OR-Tools scales better; greedy is faster but can miss the best set |
| No MDP | rerunning A* is replanning, not an MDP | value iteration would need a defined transition model |
| CLI, no frontend | brief makes a GUI optional | less visual demo |
