import pytest
from rednose_reports import count_safe_reports

def test_example():
    example = [
        "7 6 4 2 1",
        "1 2 7 8 9",
        "9 7 6 2 1",
        "1 3 2 4 5",
        "8 6 4 4 1",
        "1 3 6 7 9",
    ]
    assert count_safe_reports(example) == 2


def test_single_value():
    assert count_safe_reports(["5"]) == 1
