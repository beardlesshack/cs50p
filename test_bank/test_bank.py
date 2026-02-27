# Take care to return, not print, an int in value. Only main should call print.

from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0

def test_h():
    assert value("hi") == 20
    assert value("hey") == 20

def test_other():
    assert value("good morning") == 100
    assert value("yo") == 100


if __name__ == "__main__":
    main()
