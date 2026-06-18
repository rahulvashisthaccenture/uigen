from hello import greet


def test_greet_returns_correct_string():
    assert greet("Alice") == "Hello, Alice! Welcome to the workshop."


def test_greet_with_different_name():
    assert greet("Bob") == "Hello, Bob! Welcome to the workshop."


def test_greet_accepts_str():
    result = greet("World")
    assert isinstance(result, str)
