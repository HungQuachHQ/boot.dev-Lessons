import main
import pytest


def test_avg_luck_boost(avg_luck_boost=main.avg_luck_boost):
    assert avg_luck_boost([5, 3, 10]) == 6.0
    assert avg_luck_boost([7]) == 7.0
    assert avg_luck_boost([2, 3]) == 2.5


# Don't touch below this line
@pytest.mark.submit
def test_catches_rounding():
    try:
        test_avg_luck_boost(main.rounded_avg_luck_boost)
    except AssertionError:
        return
    raise AssertionError(
        "Your test still passes when averages are rounded down. "
        "In test_avg_luck_boost, check that avg_luck_boost([2, 3]) returns 2.5. "
        "Use the function parameter, not main.avg_luck_boost."
    )