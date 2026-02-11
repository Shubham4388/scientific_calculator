import pytest
from advanced_operations import square_root, power, sine

def test_square_root():
    assert square_root(16) == 4

def test_power():
    assert power(2, 3) == 8

def test_sine():
    assert round(sine(0), 5) == 0

def test_negative_square_root():
    with pytest.raises(ValueError):
        square_root(-4)
