import escalation as esc


def test_route_unchanged_when_the_band_is_open():
    assert esc.route(0.3, 0.0, 0.9) == "escalate" and esc.route(0.95, 0.0, 0.9) == "block" and esc.route(0.1, 0.2, 0.9) == "pass"
    assert esc.route(0.5, 0.0, 1.0) == "escalate" and esc.route(0.0, 0.0, 1.01) == "escalate"


def test_route_escalates_the_overlap_when_the_calibrations_cross():
    lo, hi = 0.52, 0.29
    assert esc.route(0.10, lo, hi) == "pass"
    assert esc.route(0.29, lo, hi) == "escalate" and esc.route(0.40, lo, hi) == "escalate" and esc.route(0.519, lo, hi) == "escalate"
    assert esc.route(0.52, lo, hi) == "block" and esc.route(0.99, lo, hi) == "block"
    assert esc.route(0.5, 0.5, 0.5) == "block" and esc.route(0.49, 0.5, 0.5) == "pass"
