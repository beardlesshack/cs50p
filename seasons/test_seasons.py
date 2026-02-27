import pytest
from seasons import minutes_lived
from datetime import date
import inflect


def test_valid_date():
    birth = date(2000, 1, 1)
    today = date.today()
    minutes = (today - birth).days * 24 * 60

    p = inflect.engine()
    expected = p.number_to_words(minutes, andwords="").capitalize()

    assert minutes_lives("2000-01-01") == expected

def test_invalid_format():
    with pytest.raises(SystemExit):
        minutes_lived("January 1, 2000")

def test_invalid_date():
    with pytest.raises(SystemExit):
        minutes_lived("2023-02-30")

def test_wrong_delimiter():
    with pytest.raises(SystemExit):
        minutes_lived("1999/01/01")

