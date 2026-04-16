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
    
    
while True:

    try:
        operation = input("Enter operator (+ - * / or q to quit): ").strip().lower()

        if operation == 'q':
            print("Goodbye!")
            break

        if not operation:
            print("Empty input, try again")
            continue

        if operation not in ['+', '-', '*', '/']:
            print("Invalid operator")
            continue

        numb1 = float(input("Enter first number: "))
        numb2 = float(input("Enter second number: "))
        
        result = calc(numb1, numb2, operation)
        print(f"{numb1} {operation} {numb2} = {result}")

    except ValueError as e:
        print("Error:", e)


# вынести все проверки из функции
# сделать меню для выхода из калькулятора

    

