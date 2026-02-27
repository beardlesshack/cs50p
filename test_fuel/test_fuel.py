# implement two or more functions that collectively test your implementations of convert and gauge thoroughly, each of whose names should begin with test_ so that you can execute your tests with:
# Take care to return, not print, an int in convert and a str in gauge. Only main should call print.
# Note that you can raise an exception like ValueError

import pytest
from fuel import convert, gauge

def test_convert_normal():
    assert convert("1/2") == 50
    assert convert("3/4") == 75
    assert convert("0/1") == 0
    assert convert("1/1") == 100

def test_convert_rounding():
    assert convert("2/3") == 67
    assert convert("1/3") == 33

def test_convert_errors():
    with pytest.raises(ValueError):
        convert("3/2")  # x > y

    with pytest.raises(ValueError):
        convert("cat/dog")  # not integers

    with pytest.raises(ValueError):
        convert("1.5/2")   # not integers

    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(98) == "98%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
