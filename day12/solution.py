import heapq
from collections import deque
from functools import cache

SIDES = "ULRD"
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(text):
    rooms = {}

    for chunk in text.split('Room "')[1:]:
        name = chunk[0]
        lines = [line.strip() for line in chunk.split("\n")[1:] if line.strip()]
        size = len(lines) // 2
        rooms[name] = (lines[:size], lines[size:])

    return rooms


def bfs(grid, start):
    n = len(grid)
    dist = {start: 0}
    queue = deque([start])

    while queue:
        r, c = queue.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "." and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))

    return dist


def mundane_summary(grid):
    n = len(grid)
    m = n // 2
    cells = {"U": (0, m), "D": (n - 1, m), "L": (m, 0), "R": (m, n - 1)}
    dist = {}

    for a in SIDES:
        reach = bfs(grid, cells[a])
        for b in SIDES:
            if a != b and cells[b] in reach:
                dist[((a, 0), (b, 0))] = reach[cells[b]]

    return dist


def make_solver(rooms):
    templates = {name: template for name, (template, _) in rooms.items()}
    width = len(next(iter(templates.values())))

    @cache
    def summary(name, depth):
        if depth == 0:
            return mundane_summary(rooms[name][1])

        span = width ** (depth - 1)
        template = templates[name]
        graph = {}

        def add_edge(u, v, w):
            graph.setdefault(u, []).append((v, w))

        for i in range(width):
            for j in range(width):
                for (a, b), d in summary(template[i][j], depth - 1).items():
                    add_edge((i, j) + a, (i, j) + b, d)

        for (i, j, side, pos) in list(graph):
            if side == "R" and j + 1 < width:
                other = (i, j + 1, "L", pos)
            elif side == "D" and i + 1 < width:
                other = (i + 1, j, "U", pos)
            else:
                continue
            if other in graph:
                add_edge((i, j, side, pos), other, 1)
                add_edge(other, (i, j, side, pos), 1)

        def outer(node):
            i, j, side, pos = node
            if side == "U" and i == 0:
                return ("U", j * span + pos)
            if side == "D" and i == width - 1:
                return ("D", j * span + pos)
            if side == "L" and j == 0:
                return ("L", i * span + pos)
            if side == "R" and j == width - 1:
                return ("R", i * span + pos)
            return None

        boundary = {node: outer(node) for node in graph if outer(node)}
        result = {}

        for source, source_port in boundary.items():
            dist = {source: 0}
            heap = [(0, source)]
            while heap:
                d, node = heapq.heappop(heap)
                if d > dist[node]:
                    continue
                for nxt, w in graph.get(node, ()):
                    nd = d + w
                    if nd < dist.get(nxt, float("inf")):
                        dist[nxt] = nd
                        heapq.heappush(heap, (nd, nxt))
            for target, target_port in boundary.items():
                if target != source and target in dist:
                    result[(source_port, target_port)] = dist[target]

        return result

    return summary


def solve(rooms, expansions, start="T"):
    summary = make_solver(rooms)
    block = summary(start, expansions + 1)
    crossings = [d for (a, b), d in block.items() if a[0] == "L" and b[0] == "R"]
    return min(crossings) if crossings else None


def driver():
    with open("test-input.txt", "r") as f:
        rooms = parse(f.read())

    print(solve(rooms, 8))


if __name__ == "__main__":
    driver()
