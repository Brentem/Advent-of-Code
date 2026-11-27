from pathlib import Path

# The puzzle input lives one directory up, next to the original program.py.
PUZZLE_INPUT = Path(__file__).parent.parent / "puzzle_input"


def is_invalid(id_str):
    """Return True if id_str is made of one piece repeated at least twice.

    For every chunk length that fits the string exactly, take the first
    chunk, repeat it, and check whether that rebuilds the whole string.
    Example: "1212" -> chunk "12" * 2 == "1212" -> invalid.
    """
    n = len(id_str)

    for length in range(1, n // 2 + 1):
        if n % length == 0:  # the chunk must fit exactly
            if id_str[:length] * (n // length) == id_str:
                return True

    return False


invalid_ids_value = 0

with open(PUZZLE_INPUT, "r") as file:
    id_ranges = file.read().strip().split(",")

for id_range in id_ranges:
    first_id, last_id = map(int, id_range.split("-"))

    for id_int in range(first_id, last_id + 1):
        if is_invalid(str(id_int)):
            invalid_ids_value += id_int

print(f"Answer: {invalid_ids_value}")
