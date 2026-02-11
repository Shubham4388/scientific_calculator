# arithmetic.py

from basic_operations import add, subtract, multiply, divide

def evaluate_expression(a, b):
    result1 = add(a, b)
    result2 = multiply(result1, 2)
    return result2
