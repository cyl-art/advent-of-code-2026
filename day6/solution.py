from collections import deque
import math
import numpy as np
from itertools import combinations

def build_graph(instructions):
    graph = {}
    for instruction in instructions:
        source, dst = instruction.split("-")
        destinations = dst.split(",")
        graph[source] = graph.get(source, set()) | {dest for dest in destinations}
        for dest in destinations:
            graph[dest] = graph.get(dest, set()) | {source}

    return graph


def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

def part1(instructions):
    graph = build_graph(instructions)

    eccentricities = {}
    for node in graph:
        distances = bfs(graph, node)
        eccentricities[node] = max(distances.values())

    return min(eccentricities.items(), key=lambda x: x[1])[0]

def part2(instructions):
    graph = build_graph(instructions)
    corners = [node for node in graph if len(graph[node]) == 2]
    N = math.isqrt(len(graph))

    for c1, c2, c3 in combinations(corners, 3):
        d1 = bfs(graph, c1)
        d2 = bfs(graph, c2)
        d3 = bfs(graph, c3)

        positions = {}

        for node in graph:
            row = (d1[node] + d3[node] - (N - 1)) // 2
            col = (d1[node] + d2[node] - (N - 1)) // 2
            positions[node] = (row, col)

        p1 = positions["1"]
        p2 = positions["2"]
        p3 = positions["3"]

        dr12 = p2[0] - p1[0]
        dc12 = p2[1] - p1[1]
        dr13 = p3[0] - p1[0]
        dc13 = p3[1] - p1[1]

        A = np.array([
            [dc12, dr12],
            [dc13, dr13]
        ])

        if round(np.linalg.det(A)) != 0:
            break

    dx12 = 29 - 47
    dy12 = 59 - 30
    dx13 = 56 - 47
    dy13 = 35 - 30

    B = np.array([
    [dx12, dy12],
    [dx13, dy13]
    ])

    U, V = np.linalg.solve(A, B)

    r1, c1 = positions["1"]
    row, col = positions["2026"]
    return np.array([47, 30]) + (col - c1) * U + (row - r1) * V


def driver():
    with open("input.txt", "r") as f:
        instructions = [line.strip() for line in f]

    print(part1(instructions))
    print(part2(instructions))


if __name__ == "__main__":
    driver()