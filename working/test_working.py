
import pytest
from working import convert


def test_valid_format():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("10:30 PM to 8:50 AM") == "22:30 to 08:50"

def test_invalid_format():

    with pytest.raises(ValueError):
        convert("9AM - 5PM")    # Testing wrong separator

    with pytest.raises(ValueError):
        convert("9:00 AM 5:00 PM") #testing missing 'to'

    with pytest.raises(ValueError):
        convert("cat")

def test_invalid_times():


    with pytest.raises(ValueError):
        convert("13 AM to 5 PM") # hour out of range (1-12)

    with pytest.raises(ValueError):
        convert("9:60 AM to 5:00 PM")   # minutes out of range (0-59)


