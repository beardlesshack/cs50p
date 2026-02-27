import pytest
from um import count

def test_single_um():
    assert count("um") == 1

def test_multiple_um():
    assert count("um um um") == 3

def test_case_insensitive():
    assert count("Um, thanks for the UM cake") == 2

def test_not_substring():
    assert count("yummy umami album") == 0
