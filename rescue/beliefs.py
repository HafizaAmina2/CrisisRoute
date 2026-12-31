"""Probabilistic reasoning: Bayes update of P(road blocked) from noisy reports."""
P_REPORT_IF_BLOCKED = 0.90
P_REPORT_IF_OPEN = 0.15

def update(prior: float, reported_blocked: bool) -> float:
    like_b = P_REPORT_IF_BLOCKED if reported_blocked else 1 - P_REPORT_IF_BLOCKED
    like_o = P_REPORT_IF_OPEN if reported_blocked else 1 - P_REPORT_IF_OPEN
    top = like_b * prior
    return top / (top + like_o * (1 - prior))
