STR_HALVES_COUNT = 2

id_ranges = ["", ""]
invalid_ids_value = 0

with open("puzzle_input", "r") as file:
    data = file.read()
    id_ranges = data.split(",")

for id_range in id_ranges:
    ids = id_range.split("-")
    first_id = int(ids[0])
    last_id = int(ids[1])

    for id_int in range(first_id, (last_id + 1)):
        id_str = str(id_int)
        half_index = len(id_str) // STR_HALVES_COUNT
        first_half = id_str[0:half_index]
        second_half = id_str[half_index:]

        if (first_half == second_half):
            invalid_ids_value += id_int

print(f"Answer: {invalid_ids_value}")
