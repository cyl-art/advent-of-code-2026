from collections import deque
import itertools

def press(curr_num, instruction, truncate=False):
    if instruction == "[bksp]":
        candidate = curr_num // 10
    elif instruction == "[oct]":
        candidate = int(oct(curr_num).replace('0o', ''))
    elif "->" in instruction:
        num_str = str(curr_num)
        instruction = instruction[1:-1]
        first, last = instruction.split("->")
        num_str = num_str.replace(first, last)
        candidate = int(num_str)
    elif "/" in instruction:
        instruction = int(instruction[2:-1])
        candidate = curr_num // instruction
    elif "*" in instruction:
        instruction = int(instruction[2:-1])
        candidate = curr_num * instruction
    else:
        instruction = instruction[1:-1]
        num_str = str(curr_num)
        num_str += instruction
        candidate = int(num_str)

    if truncate and len(str(candidate)) > 4:
        return curr_num

    return candidate

def part1(instructions):
    permutations = []
    for r in range(0, 4):
        permutations.extend(itertools.product(instructions, repeat=r))

    seen_numbers = set()
    for permutation in permutations:
        curr_num = 0
        for instruction in permutation:
            curr_num = press(curr_num, instruction)

        if curr_num not in seen_numbers:
            seen_numbers.add(curr_num)

    return sum(seen_numbers)


def part2(instructions):
    seen_numbers = {0}
    queue = deque([0])
    while queue:
        curr_num = queue.popleft()
        for instruction in instructions:
            candidate = press(curr_num, instruction, truncate=True)

            if candidate not in seen_numbers:
                seen_numbers.add(candidate)
                queue.append(candidate)

    return sum(seen_numbers)

def driver():
    with open("test-input.txt", "r") as f:
        instructions = f.read().split()

    print(part1(instructions))
    print(part2(instructions))


if __name__ == "__main__":
    driver()