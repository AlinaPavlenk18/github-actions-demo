from myapp.app import add, subtract

def test_add():
    assert add(11, 27) == 38
    assert add(-7, 4) == -3

def test_subtract():
    assert subtract(12, 5) == 7
    assert subtract(4, 9) == -5