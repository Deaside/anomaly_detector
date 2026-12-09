import pytest
from algorithms import detect_iqr


@pytest.mark.parametrize(
    "values, result",
    [
        ([10, 11, 12, 13, 14], []),
        ([10, 10, 10, 10, 10], []),
        ([10, 10, 10, 10, 10, 100], [5]),
        ([-100, 10, 10, 10, 10, 10], [0]),
        ([10, 100, 10, 10, -50, 10, 10], [1, 4]),
        ([10.5, 10.5, 10.5, 10.5, 99.9], [4]),
    ],
)
def test_detect_iqr(values, result):
    result_calc = detect_iqr(values)
    assert result == result_calc
