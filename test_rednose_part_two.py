import pytest
from rednose_reports import count_safe_reports_part_two

def test_count_safe_reports_part_two():
    example = [
        "7 6 4 2 1",   
        "1 2 7 8 9",   
        "9 7 6 2 1",   
        "1 3 2 4 5",   
        "8 6 4 4 1",   
        "1 3 6 7 9",  
    ]
    
    assert count_safe_reports_part_two(example) == 4
