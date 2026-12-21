import math
import random

RULES = 'Answer "yes" if given number is prime. Otherwise answer "no".'
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_prime(number: int) -> bool:
    if number < 2:
        return False

    limit = math.isqrt(number)
    for divisor in range(2, limit + 1):
        if number % divisor == 0:
            return False

    return True


def generate_round() -> tuple[str, str]:
    number = random.randint(MIN_NUMBER, MAX_NUMBER)
    correct_answer = "yes" if is_prime(number) else "no"
    return str(number), correct_answer
