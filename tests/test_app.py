from app import valid_grade

def test_valid_grade_zero():
    assert valid_grade(0) is True

def test_valid_grade_hundred():
    # Ataylab xato: 100 to'g'ri baho, lekin False deb yozdik
    assert valid_grade(100) is False

def test_valid_grade_negative():
    assert valid_grade(-1) is False

def test_valid_grade_above_hundred():
    assert valid_grade(101) is False

def test_valid_grade_boolean():
    assert valid_grade(True) is False

def test_valid_grade_string():
    assert valid_grade("90") is False
