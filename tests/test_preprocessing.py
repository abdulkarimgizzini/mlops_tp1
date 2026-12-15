import pytest

from src.preprocessing import clean_prices, normalize_value


def test_clean_prices_filters_invalid():
    raw = [100000, None, -50, 0, 250000.5]
    assert clean_prices(raw) == [100000.0, 250000.5]


@pytest.mark.parametrize(
    "val, min_val, max_val, expected",
    [
        (50, 0, 100, 0.5),
        (0, 0, 100, 0.0),
        (100, 0, 100, 1.0),
        (42, 42, 42, 0.0),
    ],
)
def test_normalize_value(val, min_val, max_val, expected):
    assert normalize_value(val, min_val, max_val) == expected
