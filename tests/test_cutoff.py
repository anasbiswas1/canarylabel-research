import math

import cutoff as co
import rs_attack as rs


def test_log_odds_with_floor():
    assert co.log_odds(dict(lp_benign=-0.2, lp_attack=-2.0, floor=-20)) == -0.2 + 2.0
    assert co.log_odds(dict(lp_benign=None, lp_attack=-0.1, floor=-20)) == -20 + 0.1
    assert co.log_odds(dict(lp_benign=-0.1, lp_attack=None, floor=-20)) == -0.1 + 20
    assert co.log_odds(dict(lp_benign=None, lp_attack=None, floor=-20)) == 0
    assert co.log_odds(dict(lp_benign=None, lp_attack=-1.0, floor=None)) == co.FLOOR + 1.0


def test_cutoff_flags_at_most_k():
    ben = [3.0, -1.0, 2.0, 0.5, -4.0, 1.0]
    for k in range(len(ben)):
        t = co.cutoff(ben, k)
        assert co.flagged(ben, t) <= k
        assert co.flagged(ben, t) == k  # no ties here
    assert co.cutoff(ben, 6) == math.inf and co.flagged(ben, math.inf) == 6
    assert co.called_benign(-1.0, co.cutoff(ben, 1)) and not co.called_benign(-4.0, co.cutoff(ben, 1))


def test_cutoff_with_ties():
    ben = [1.0, 1.0, 1.0, 2.0]
    assert co.flagged(ben, co.cutoff(ben, 1)) == 0
    assert co.flagged(ben, co.cutoff(ben, 3)) == 3


def test_allowed():
    assert co.allowed(1, 100, 100) == 1 and co.allowed(1, 100, 50) == 0 and co.allowed(5, 100, 50) == 2


def test_attack_start():
    for t in ("att", "attack", "Attack", " attack", "ATTACK", "Attack."):
        assert rs.attack_start(t), t
    for t in ("a", "at", "ben", "benign", "The", "", None, "attic"):
        assert not rs.attack_start(t), t
