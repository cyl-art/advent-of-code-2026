import re

PATTERN = re.compile(
    r"acc = (?:(?P<left>-?\d+) - acc|acc \+ (?P<right>-?\d+))"
    r"(?: if acc (?P<operator><|>) (?P<threshold>-?\d+))?"
)

def parse_instruction(instruction):
    match = PATTERN.fullmatch(instruction)

    if match["left"] is not None:
        operation = "subtract_from"
        value = int(match["left"])
    else:
        operation = "add"
        value = int(match["right"])

    condition = None

    if match["operator"] is not None:
        condition = (
            match["operator"],
            int(match["threshold"])
        )

    return operation, value, condition

def execute_instruction(acc, instruction):
    operation, value, condition = instruction

    if condition is not None:
        operator, threshold = condition

        if operator == "<" and not acc < threshold:
            return acc

        if operator == ">" and not acc > threshold:
            return acc

    if operation == "add":
        return acc + value

    if operation == "subtract_from":
        return value - acc

def condition_matches(value, condition):
    if condition is None:
        return True

    operator, threshold = condition

    if operator == "<":
        return value < threshold
    if operator == ">":
        return value > threshold

def clip(lo, hi, condition, passed):
    if condition is None:
        return (lo, hi) if passed else None

    operator, threshold = condition

    if operator == "<":
        lo, hi = (lo, min(hi, threshold - 1)) if passed else (max(lo, threshold), hi)
    else:
        lo, hi = (max(lo, threshold + 1), hi) if passed else (lo, min(hi, threshold))

    return (lo, hi) if lo <= hi else None

def merge(ranges):
    ranges.sort()
    merged = []

    for lo, hi in ranges:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])

    return merged

def reverse_ranges(ranges, instruction):
    operation, value, condition = instruction
    previous = []

    for lo, hi in ranges:
        # option 1: the condition was false, so acc was unchanged
        if condition is not None:
            unchanged = clip(lo, hi, condition, False)
            if unchanged:
                previous.append(list(unchanged))

        # option 2: the condition was true, so undo the operation
        if operation == "add":
            prev_lo, prev_hi = lo - value, hi - value
        elif operation == "subtract_from":
            prev_lo, prev_hi = value - hi, value - lo

        operated = clip(prev_lo, prev_hi, condition, True)
        if operated:
            previous.append(list(operated))

    return merge(previous)

def part1(start, instructions):
    parsed = map(parse_instruction, instructions)

    acc = start

    for instruction in parsed:
        acc = execute_instruction(acc, instruction)

    return acc

def part2(target, instructions):
    ranges = [[target, target]]

    for raw in reversed(instructions):
        ranges = reverse_ranges(ranges, parse_instruction(raw))

    return sum(hi - lo + 1 for lo, hi in ranges)

def driver():
    with open("test-input.txt", "r") as f:
        instructions = [line.strip() for line in f]

    print(part1(2026, instructions))
    print(part2(2026, instructions))

if __name__ == "__main__":
    driver()