from src.app import generate_code


def test_addition_code():
    code = generate_code("Create a Python function to add two numbers")

    assert "def add_numbers" in code
    assert "return a + b" in code


def test_factorial_code():
    code = generate_code("Create a factorial function")

    assert "def factorial" in code
    assert "return result" in code


def test_calculator_code():
    code = generate_code("Create a calculator")

    assert "def calculator" in code
    assert "operation" in code