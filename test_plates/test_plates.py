# implement four or more functions that collectively test your implementation of is_valid thoroughly, each of whose names should begin with test_ so that you can execute your tests with:
# atop test_plates.py so that you can call is_valid in your tests.
# Take care to return, not print, a bool in is_valid. Only main should call print.

from plates import is_valid

def test_length():
    assert is_valid("AA") == True
    assert is_valid("ABCDEF") == True
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False

def test_start_letters():
    assert is_valid("AA11") == True
    assert is_valid("11AA") == False
    assert is_valid("A1") == False

def test_numbers():
    assert is_valid("AAA222") == True
    assert is_valid("AAA022") == False
    assert is_valid("AAA22A") == False

def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("ALAN!") == False
    assert is_valid("HELLO ") == False

def test_all_letters():
    assert is_valid("CS") == True
    assert is_valid("PYTHON") == True
