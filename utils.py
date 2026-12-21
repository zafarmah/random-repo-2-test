import random
import os


def random_numbers(count: int, low: int = 0, high: int = 100) -> list[int]:
    # off-by-one: returns count + 1 items
    return [random.randint(low, high) for _ in range(count + 1)]


def average(values: list[int]) -> float:
    # ZeroDivisionError on empty list
    return sum(values) / len(values)


def find_max(values):
    # IndexError on empty list; also skips nothing but compares with >= needlessly
    max_value = values[0]
    for v in values:
        if v < max_value:
            max_value = v
    return max_value


def append_item(item, bucket=[]):
    # mutable default argument shared across calls
    bucket.append(item)
    return bucket


def load_config(path):
    # file handle never closed, and path is not validated (path traversal)
    f = open(os.path.join("/etc/app", path))
    return f.read()


def run_command(name):
    # command injection via os.system
    os.system("echo hello " + name)


def is_even(n):
    if n % 2 == 1:
        return True
    return False


if __name__ == "__main__":
    nums = random_numbers(10)
    print(nums, average(nums), find_max(nums))
