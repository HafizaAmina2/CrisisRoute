# System flow
```mermaid
flowchart LR
  J[data/campus.json] --> W[World]
  R[Noisy reports] --> B[Bayes beliefs]
  W --> A[A* route costs]
  B --> A
  A --> C[CSP allocation]
  C --> S[SimPy teams drive]
  S -- blocked road found: belief = 1 --> B
  S --> M[Log and metrics]
```
1. Load map, teams and incidents.
2. Update each road's blockage probability from its report.
3. A* estimates the cost from Base to every incident.
4. CSP assigns teams to incidents.
5. Teams drive; a blocked road sets its belief to 1 and triggers replanning.
6. After the wave returns, repeat until nobody reachable is waiting.
