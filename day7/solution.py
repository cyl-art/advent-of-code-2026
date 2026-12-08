from sympy import symbols, linsolve


def build_equations(instructions, axis):
    points = {}

    def p(name):
        if name not in points:
            points[name] = symbols(name)
        return points[name]

    equations = []
    for instruction in instructions:
        words = instruction.split(" ")
        if words[2] == "at":
            # A is at x,y  ->  A - x = 0
            equations.append(p(words[0]) - int(words[3].split(",")[axis]))
        elif words[-2] == "from":
            # A is dx,dy from B  ->  A - B - dx = 0
            equations.append(p(words[0]) - p(words[-1]) - int(words[2].split(",")[axis]))
        elif words[2] == "between":
            # M is between A and B  ->  2M - A - B = 0
            equations.append(2 * p(words[0]) - p(words[3]) - p(words[5]))
    return equations, points


def solve_axis(instructions, axis, target):
    equations, points = build_equations(instructions, axis)
    names = list(points)
    (solution,) = linsolve(equations, [points[name] for name in names])
    return solution[names.index(target)]


def solution(instructions, target):
    return (solve_axis(instructions, 0, target), solve_axis(instructions, 1, target))


def driver():
    with open("input.txt", "r") as f:
        instructions = [line.strip() for line in f]

    print(solution(instructions, "SHOVEL"))
    print(solution(instructions, "X"))


if __name__ == "__main__":
    driver()
