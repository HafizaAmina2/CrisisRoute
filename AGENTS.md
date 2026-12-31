# Instructions for coding agents
Structure: rescue/ (logic), data/ (synthetic scenarios), tests/, results/, main.py.
- Keep modules single-purpose, functions small, randomness seeded.
- A* heuristic must stay admissible (traffic factor >= 1).
- No real personal or emergency data; simulation only.
- Run `python -m pytest` after changes; regenerate results/ if behaviour changes.
