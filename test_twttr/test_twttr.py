import pytest
from twttr import shorten

def test_lowercase():
    assert shorten("twitter") == "twttr"

def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"

def test_mixed_case():
    assert shorten("Twitter") == "Twttr"

def test_punctuation():
    assert shorten("What's your name?") == "Wht's yr nm?"

def test_numbers():
    assert shorten("CS50P") == "CS50P"

if __name__ == "__main__":
    main()
