from numb3rs import validate

def test_valid_ips():
    assert validate("0.0.0.0") is True
    assert validate("255.255.255.255") is True
    assert validate("192.168.25.1") is True

def test_invalid_ips():
    assert validate("256.1.1.1") is False
    assert validate("1.256.1.1") is False
    assert validate("1.1.256.1") is False
    assert validate("1.1.1.256") is False
    assert validate("1.2.3.4.5") is False
    assert validate("cat") is False
    assert validate("-1.0.0.0") is False
    assert validate("001.01.01.01") is False
