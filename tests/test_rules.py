from src.rules import simple_rule

def test_in_range_number():
    result = simple_rule(100)
    assert "In range" in result

def test_invalid_input():
    result = simple_rule("hello")
    assert "Invalid input" in result
