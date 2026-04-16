print("Calculator")

from typing import Literal

def calc(n1:float,n2: float,op: Literal['+','-','*','/']) -> float:
    if op == '+':
        return n1 + n2
    elif op == '-':
        return n1 - n2
    elif op == '*':
        return n1 * n2
    elif op == '/': 
        if n2 == 0:
            raise ZeroDivisionError("Division by zero")
        return n1/n2
    else:
        raise ValueError("Unknown operator")
    
while True:

    try:
        numb1 = float(input("Enter first number: "))
        numb2 = float(input("Enter second number: "))
        operation = input("Enter operator: ")

        result = calc(numb1, numb2, operation)
        print(f"{numb1} {operation} {numb2} = {result}")

    except ValueError as e:
        print("Error:", e)


# вынести все проверки из функции
# сделать меню для выхода из калькулятора

    

