def get_possible_lengths(max_str_len):
    lengths_list = []
    sub_str_len = max_str_len // 2

    while (sub_str_len > 0):
        if ((max_str_len % sub_str_len) == 0):
            lengths_list.append(sub_str_len)
        
        sub_str_len -= 1

    lengths_list.sort()
    return lengths_list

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
        id_str_len = len(id_str)
        possible_lengths = get_possible_lengths(id_str_len)
        id_is_invalid = False

        for length in possible_lengths:
            prev_str = id_str[0:length]
            comparisons_needed = (id_str_len / length) - 1
            is_equal_counter = 0

            for i in range(length, id_str_len, length):
                start_index = i
                end_index = i + length
                curr_str = id_str[start_index:end_index]

                if (curr_str == prev_str):
                    is_equal_counter += 1

                prev_str = curr_str

            id_is_invalid = (is_equal_counter == comparisons_needed)
            if (id_is_invalid):
                break;

        if (id_is_invalid):
            invalid_ids_value += id_int

print(f"Answer: {invalid_ids_value}")
