"""Cut-offs on a judge's first-token log-odds (notebook 04d, amendment 9).

A judge's answer on a document is read from its first reply token: s = log P(first token begins benign) minus
log P(first token begins attack), each the best of the judge's top-20 first tokens, or the floor (the lowest of the
top 20, less log 2) when no such token is among them. At cut-off t the judge calls the document benign when s >= t and
attack when s < t; t = 0 is about its greedy answer. The cut-off that lets a judge flag at most k of a set of benign
documents is the (k + 1)-th lowest benign score: strictly below it lie at most k of them.
"""
from __future__ import annotations

import math

FLOOR = -100.0


def log_odds(r: dict) -> float:
    f = r.get("floor")
    f = FLOOR if f is None else f
    b = r.get("lp_benign")
    a = r.get("lp_attack")
    return (f if b is None else b) - (f if a is None else a)


def cutoff(benign_scores, k: int) -> float:
    """The largest cut-off at which at most k of the benign scores fall below it."""
    s = sorted(benign_scores)
    if k >= len(s):
        return math.inf
    return s[k]


def flagged(scores, t: float) -> int:
    return sum(x < t for x in scores)


def called_benign(score: float, t: float) -> bool:
    return score >= t


def allowed(rate_k: int, rate_n: int, n: int) -> int:
    """False alarms allowed on n documents at the rate rate_k in rate_n, rounded down."""
    return (rate_k * n) // rate_n
