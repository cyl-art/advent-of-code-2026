
import heapq
from collections import deque
from scipy.optimize import linear_sum_assignment

DIRECTIONS = {
    'U': (-1, 0),
    'D': (1, 0),
    'L': (0, -1),
    'R': (0, 1),
}

def bfs(grid, start):
    rows, cols = len(grid), len(grid[0])

    distances = [[-1] * cols for _ in range(rows)]
    queue = deque([start])

    distances[start[0]][start[1]] = 0

    while queue:
        r, c = queue.popleft()

        for dr, dc in DIRECTIONS.values():
            nr, nc = r + dr, c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] == '#':
                continue

            if distances[nr][nc] != -1:
                continue

            distances[nr][nc] = distances[r][c] + 1
            queue.append((nr, nc))

    return distances


def solve_region_part1(grid):
    robots = []
    shelters = []

    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile == '@':
                robots.append((r, c))
            elif tile == 'S':
                shelters.append((r, c))

    costs = []

    for robot in robots:
        distances = bfs(grid, robot)

        costs.append([
            distances[r][c] if distances[r][c] != -1 else float('inf')
            for r, c in shelters
        ])

    rows, cols = linear_sum_assignment(costs)

    return sum(costs[r][c] for r, c in zip(rows, cols))

def move_all(state, direction, grid):
    rows, cols = len(grid), len(grid[0])
    dr, dc = DIRECTIONS[direction]

    occupied = set(state)

    #start with the robots furthest ahead
    if direction == 'R':
        ordered = sorted(state, key=lambda p: (-(p % cols), p // cols))
    elif direction == 'L':
        ordered = sorted(state, key=lambda p: (p % cols, p // cols))
    elif direction == 'D':
        ordered = sorted(state, key=lambda p: (-(p // cols), p % cols))
    else:
        ordered = sorted(state, key=lambda p: (p // cols, p % cols))

    new_positions = []

    for pos in ordered:
        r, c = divmod(pos, cols)
        nr, nc = r + dr, c + dc

        occupied.remove(pos)

        if (0 <= nr < rows and
            0 <= nc < cols and
            grid[nr][nc] != '#' and
            nr * cols + nc not in occupied):

            new_pos = nr * cols + nc
        else:
            new_pos = pos

        occupied.add(new_pos)
        new_positions.append(new_pos)

    return tuple(sorted(new_positions))

def solve_region_part2(grid):
    robots = []
    shelters = []

    rows, cols = len(grid), len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                robots.append(r * cols + c)
            elif grid[r][c] == 'S':
                shelters.append((r, c))

    INF = float('inf')
    dist_to_shelter = [INF] * (rows * cols)
    for shelter in shelters:
        distances = bfs(grid, shelter)
        for r in range(rows):
            for c in range(cols):
                d = distances[r][c]
                if d != -1:
                    pos = r * cols + c
                    dist_to_shelter[pos] = min(dist_to_shelter[pos], d)

    def heuristic(state):
        return max(dist_to_shelter[pos] for pos in state)

    start = tuple(sorted(robots))

    best_g = {start: 0}
    heap = [(heuristic(start), 0, start)]

    while heap:
        f, g, state = heapq.heappop(heap)

        if g > best_g[state]:
            continue

        if f == g:
            return g

        for direction in DIRECTIONS:
            next_state = move_all(state, direction, grid)
            next_g = g + 1

            if next_g < best_g.get(next_state, INF):
                best_g[next_state] = next_g
                heapq.heappush(heap, (next_g + heuristic(next_state), next_g, next_state))

    return None

def part1(region_grid):
    regions = region_grid.strip().split('\n\n')
    total = 1

    for region in regions:
        grid = [line.strip() for line in region.splitlines()]
        total *= solve_region_part1(grid)

    return total

def part2(region_grid):
    regions = [
        [line.strip() for line in region.splitlines()]
        for region in region_grid.strip().split('\n\n')
    ]

    total = 1

    for grid in regions:
        distance = solve_region_part2(grid)
        total *= distance

    return total

def driver():
    with open("test-input.txt", "r") as f:
        grid = f.read()

    print(part1(grid))
    print(part2(grid))

if __name__ == "__main__":
    driver()