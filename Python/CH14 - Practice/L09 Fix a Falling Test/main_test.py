import pytest
from main import avg_luck_boost


def test_avg_luck_boost():
    assert avg_luck_boost([5, 3, 10]) == 6.0
    assert avg_luck_boost([7]) == 7.0
    assert avg_luck_boost([2, 3]) == 2.5
    assert avg_luck_boost([]) == 0.0


@pytest.mark.submit
def test_some_zero_boosts():
    assert avg_luck_boost([0, 2, 0, 3]) == 1.25