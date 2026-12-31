# CrisisRoute: Rescue Dispatch Under Uncertain Roads
**Problem:** in an emergency, roads may be blocked, reports are unreliable and teams have limited capacity. Which team should go where, and by which route?

## Run (Python 3.10+)
    pip install -r requirements.txt
    python main.py demo --seed 3 --block Library Labs
    python main.py evaluate
    python -m pytest

## Features and course concepts
| Topic | File | Evidence |
|---|---|---|
| A* informed search | rescue/search.py | matches NetworkX Dijkstra on all node pairs |
| CSP (backtracking, branch and bound) | rescue/allocate.py | uniqueness test |
| Probabilistic reasoning (Bayes) | rescue/beliefs.py | update test, evaluation |
| Agents / PEAS | rescue/simulate.py | dispatch, observe, replan loop |

**PEAS.** Performance: severity-weighted timely rescues. Environment: partially observable, stochastic road map. Actuators: dispatch and route teams. Sensors: noisy blockage reports, direct discovery on arrival.

**Stack:** Python, SimPy (simulation), NetworkX (independent check of A*), pytest. Map and incidents are synthetic. Results: results/evaluation.md.

## Tools explored and their limits
| Tool | Use | Limitation seen in this design |
|---|---|---|
| SimPy | team travel as concurrent processes on a simulated clock | road capacity and congestion are not modelled unless added explicitly |
| NetworkX | independent shortest-path check of our A* | the check covers travel time only, not the risk penalty |

## Specification
**Input:** data/campus.json (roads, teams, incidents), seed, optional blocked roads. **Output:** dispatch log with routes, and metrics.
**Constraints:** team capacity, one team per incident per wave, confirmed blocked roads never used.
**Acceptance tests:** tests/test_core.py.
