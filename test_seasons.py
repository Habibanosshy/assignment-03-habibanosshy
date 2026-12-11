from datetime import date
from seasons import get_minutes


def test_get_minutes():
    assert get_minutes(date(2025, 1, 1), date(2026, 1, 1)) == 525600
    assert get_minutes(date(2024, 1, 1), date(2026, 1, 1)) == 1052640
    assert get_minutes(date(2026, 1, 1), date(2026, 1, 2)) == 1440
