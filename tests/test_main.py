from app.main import addiere

def test_addiere_positiv():
    assert addiere(2, 3) == 5

def test_addiere_negativ():
    assert addiere(-1, -1) == -2

def test_addiere_null():
    assert addiere(0, 0) == 0