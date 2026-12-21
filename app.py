def valid_grade(x):
    return isinstance(x, int) and not isinstance(x, bool) and 0 <= x <= 100
