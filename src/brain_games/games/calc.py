import random

RULES = "What is the result of the expression?"
OPERATORS = ("+", "-", "*")
MIN_NUMBER = 1
MAX_NUMBER = 50

def calculate(num1: int, num2: int, operator: str) -> int:
    match operator:
        case "+":
            return num1 + num2
        case "-":
            return num1 - num2
        case "*":
            return num1 * num2
        case _:
            raise ValueError(f"Unsupported operator: {operator}")

def generate_round() -> tuple[str, str]:
    num1 = random.randint(MIN_NUMBER, MAX_NUMBER)
    num2 = random.randint(MIN_NUMBER, MAX_NUMBER)
    operator = random.choice(OPERATORS)

    question = f"{num1} {operator} {num2}"
    correct_answer = str(calculate(num1, num2, operator))
    return question, correct_answer
