import random

RULES = "Find the greatest common divisor of given numbers."
MIN_NUMBER = 1
MAX_NUMBER = 100

def find_gcd(num1: int, num2: int) -> int:
    while num2 != 0:
        num1, num2 = num2, num1 % num2
    return num1

def generate_round() -> tuple[str, str]:
    num1 = random.randint(MIN_NUMBER, MAX_NUMBER)
    num2 = random.randint(MIN_NUMBER, MAX_NUMBER)

    question = f"{num1} {num2}"
    correct_answer = str(find_gcd(num1, num2))
    return question, correct_answer
