# Tests for our app
# pytest will automatically find and run these tests

import pytest
from app import add, subtract, multiply, divide, is_even, greet


# Test the add function
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


# Test the subtract function
def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(10, 10) == 0
    assert subtract(0, 5) == -5


# Test the multiply function
def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 100) == 0
    assert multiply(-2, 3) == -6


# Test the divide function
def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3


# Test that divide by zero raises an error
def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


# Test the is_even function
def test_is_even():
    assert is_even(2) is True
    assert is_even(4) is True
    assert is_even(3) is False
    assert is_even(0) is True


# Test the greet function
def test_greet():
    assert greet("Alice") == "Hello, Alice!"
    assert greet("") == "Hello, stranger!"
    assert greet(None) == "Hello, stranger!"
