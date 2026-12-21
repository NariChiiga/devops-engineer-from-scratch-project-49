import random

RULES = "What number is missing in the progression?"
MIN_START = 1
MAX_START = 50
MIN_STEP = 1
MAX_STEP = 10
MIN_LENGTH = 5
MAX_LENGTH = 10

def build_progression(start: int, step: int, length: int) -> list[int]:
    return [start + index * step for index in range(length)]

def generate_round() -> tuple[str, str]:
    start = random.randint(MIN_START, MAX_START)
    step = random.randint(MIN_STEP, MAX_STEP)
    length = random.randint(MIN_LENGTH, MAX_LENGTH)

    progression = build_progression(start, step, length)
    hidden_index = random.randrange(length)
    correct_answer = str(progression[hidden_index])

    items = [str(num) for num in progression]
    items[hidden_index] = ".."
    question = " ".join(items)

    return question, correct_answer
