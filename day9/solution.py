from collections import deque

SHAPES = {
    '|': {'U', 'D'},
    '-': {'L', 'R'},
    'F': {'D', 'R'},
    '7': {'D', 'L'},
    'L': {'U', 'R'},
    'J': {'U', 'L'},
}

DIRECTIONS = {
    'U': (-1, 0, 'D'),
    'D': (1, 0, 'U'),
    'L': (0, -1, 'R'),
    'R': (0, 1, 'L'),
}

PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def initialize_possibilities(grid):
    possibilities = {}

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == '#':
                continue

            if cell == '.':
                possibilities[(y, x)] = set(SHAPES)
            else:
                possibilities[(y, x)] = {cell}

    return possibilities

def get_neighbors(cell, height, width):
    y, x = cell

    for direction, (dy, dx, opposite) in DIRECTIONS.items():
        ny, nx = y + dy, x + dx

        if 0 <= ny < height and 0 <= nx < width:
            yield direction, (ny, nx), opposite

def propagate_local(grid, possibilities):
    height = len(grid)
    width = len(grid[0])

    queue = deque()
    queued = set()

    def enqueue(cell):
        if cell not in queued:
            queue.append(cell)
            queued.add(cell)

    for cell in possibilities:
        enqueue(cell)

    while queue:
        y, x = queue.popleft()
        queued.remove((y, x))

        valid_shapes = set()

        for shape in possibilities[(y, x)]:
            connections = SHAPES[shape]
            valid = True

            for direction, (dy, dx, opposite) in DIRECTIONS.items():
                ny, nx = y + dy, x + dx

                if not (0 <= ny < height and 0 <= nx < width):
                    if direction in connections:
                        valid = False
                        break
                    continue

                if grid[ny][nx] == '#':
                    if direction in connections:
                        valid = False
                        break
                    continue

                neighbor_shapes = possibilities[(ny, nx)]

                if not any(
                    (direction in connections) ==
                    (opposite in SHAPES[neighbor_shape])
                    for neighbor_shape in neighbor_shapes
                ):
                    valid = False
                    break

            if valid:
                valid_shapes.add(shape)

        if valid_shapes != possibilities[(y, x)]:
            possibilities[(y, x)] = valid_shapes

            for dy, dx, _ in DIRECTIONS.values():
                ny, nx = y + dy, x + dx

                if (ny, nx) in possibilities:
                    enqueue((ny, nx))

    return possibilities

def get_connection_sets(possibilities):
    possible = {}
    required = {}

    for cell, shapes in possibilities.items():
        connections = [SHAPES[s] for s in shapes]

        possible[cell] = set.union(*connections)
        required[cell] = set.intersection(*connections)

    return possible, required

def valid_single_loop(possibilities, height, width):
    possible, required = get_connection_sets(possibilities)

    start = next(iter(possibilities))
    visited = {start}
    queue = deque([start])

    while queue:
        cell = queue.popleft()

        for direction, neighbor, opposite in get_neighbors(
            cell, height, width
        ):
            if neighbor not in possibilities or neighbor in visited:
                continue

            if (direction in possible[cell] and
                opposite in possible[neighbor]):

                visited.add(neighbor)
                queue.append(neighbor)

    if len(visited) != len(possibilities):
        return False

    visited = set()

    for start in possibilities:
        if start in visited:
            continue

        component = set()
        queue = deque([start])
        visited.add(start)
        edge_count = 0

        while queue:
            cell = queue.popleft()
            component.add(cell)

            for direction, neighbor, opposite in get_neighbors(
                cell, height, width
            ):
                if neighbor not in possibilities:
                    continue

                if (direction in required[cell] and
                    opposite in required[neighbor]):

                    edge_count += 1

                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

        edge_count //= 2

        if edge_count >= len(component):
            if len(component) < len(possibilities):
                return False

    return True

def search(grid, possibilities):
    height = len(grid)
    width = len(grid[0])

    possibilities = {
        cell: shapes.copy()
        for cell, shapes in possibilities.items()
    }

    propagate_local(grid, possibilities)

    if any(not shapes for shapes in possibilities.values()):
        return None

    if not valid_single_loop(possibilities, height, width):
        return None

    unresolved = [
        cell for cell, shapes in possibilities.items()
        if len(shapes) > 1
    ]

    if not unresolved:
        return possibilities

    cell = min(unresolved, key=lambda c: len(possibilities[c]))

    for shape in sorted(possibilities[cell]):
        branch = {
            c: shapes.copy()
            for c, shapes in possibilities.items()
        }

        branch[cell] = {shape}

        result = search(grid, branch)

        if result is not None:
            return result

    return None

def get_print_time(grid):
    height = len(grid)
    width = len(grid[0])

    print_time = 0

    for x in range(height):
        for y in range(width):
            if grid[x][y] == "#" or grid[x][y] == ".":
                continue

            print_time += (1 + x + 1000 * y) * PRINT_TIMES[grid[x][y]]

    return print_time

def part1(grid):
    possibilities = initialize_possibilities(grid)
    propagate_local(grid, possibilities)

    solved = [list(row) for row in grid]

    for (y, x), shapes in possibilities.items():
        if len(shapes) == 1:
            solved[y][x] = next(iter(shapes))

    solved_grid = [''.join(row) for row in solved]
    return get_print_time(solved_grid)

def part2(grid):
    possibilities = initialize_possibilities(grid)
    result = search(grid, possibilities)

    solved = [list(row) for row in grid]

    for (y, x), shapes in result.items():
        solved[y][x] = next(iter(shapes))

    solved_grid = [''.join(row) for row in solved]
    return get_print_time(solved_grid)

def driver():
    with open("test-input.txt", "r") as f:
        grid = [list(line.strip()) for line in f]

    print(part1(grid))
    print(part2(grid))

if __name__ == "__main__":
    driver()
