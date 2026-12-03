def part1(instructions):
    char_to_idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    dist = 0
    curr_idx = 0
    for instruction in instructions:
        if char_to_idx[instruction] > curr_idx:
            dist += char_to_idx[instruction] - curr_idx
        else:
            dist += (6 + char_to_idx[instruction]) - curr_idx

        curr_idx = char_to_idx[instruction]

    return dist

def part2(instructions):
    char_to_idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    idx_to_char = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}

    freq_map = {}
    for instruction in instructions:
        freq_map[instruction] = freq_map.get(instruction, 0) + 1

    dist = 0
    curr_idx = 0
    while freq_map:
        candidate = curr_idx
        for _ in range(6):
            if freq_map.get(idx_to_char[candidate], 0) > 0:
                instruction = idx_to_char[candidate]
                freq_map[instruction] -= 1
                if freq_map[instruction] == 0:
                    del freq_map[instruction]
                break
            else:
                candidate = candidate - 1 if candidate != 0 else 5

        if char_to_idx[instruction] > curr_idx:
            dist += char_to_idx[instruction] - curr_idx
        else:
            dist += (6 + char_to_idx[instruction]) - curr_idx

        curr_idx = char_to_idx[instruction]

    return dist



def driver():
    with open("input.txt", "r") as f:
        instructions = f.read().strip()

    print(part1(instructions))
    print(part2(instructions))


if __name__ == "__main__":
    driver()