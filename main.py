import math

def calculate_y(a):
    if a <= 1:
        return "Ошибка: значение a должно быть больше 1"

    return math.log(math.log(a))