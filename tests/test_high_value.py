from lib.high_value import *

def test_6_higher_than_2():
    hv = HighValue(6, 2)
    hv.get_highest()

    result = hv.get_highest()
    assert result == "First value is higher"