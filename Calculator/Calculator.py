from typing import Union


def calculator(a: Union[int, float] = 0, operator: str = "+", b: Union[int, float] = 0) -> Union[int, float, str]:
    """
    Функция калькулятор

    a: int or float
    operator: str (+, -, *, /)
    b: int or float
    return: int or float or str
    """

    # if type(a) not in [int, float] or type(b) not in [int, float]:
    #   return "Ошибка ввода данных"

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or not isinstance(operator, str):
        return "Ошибка ввода данных"

    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Ошибка деления на ноль"
        return a / b
    else:
        return "Ошибка оператора"


result = calculator(10, '+', 11)
print(result)
