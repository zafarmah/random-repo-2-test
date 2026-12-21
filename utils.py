import random


def random_numbers(count: int, low: int = 0, high: int = 100) -> list[int]:
    return [random.randint(low, high) for _ in range(count)]


def average(values: list[int]) -> float:
    return sum(values) / len(values)


def find_max(values):
    max_value = values[0]
    for v in values:
        if v > max_value:
            max_value = v
    return max_value


if __name__ == "__main__":
    nums = random_numbers(10)
    print(nums, average(nums), find_max(nums))
