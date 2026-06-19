import pytest
from main import calculate_y

def test_positive_number_10():
    assert round(calculate_y(10), 2) == 0.83

def test_positive_number_3():
    assert round(calculate_y(3), 3) == 0.094

def test_boundary_value():
    assert calculate_y(1) == "Ошибка: значение a должно быть больше 1"

def test_negative_value():
    assert calculate_y(-3) == "Ошибка: значение a должно быть больше 1"

if __name__ == "__main__": 
    test_positive_number_10() 
    test_positive_number_3() 
    test_boundary_value() 
    test_negative_value()