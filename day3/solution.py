def is_in_bound(point, H, W):
    x, y = point
    if x < 0 or x >= H or y < 0 or y >= W:
        return False

    return True


def part1(mapping):
    count = 0

    H, W = len(mapping), len(mapping[0])
    for x in range(H):
        for y in range(W):
            if mapping[x][y] != "#":
                continue

            for d in range(1, min(H - x, W - y)):
                if (
                    mapping[x + d][y + d] == "#"
                    and mapping[x][y + d] == "#"
                    and mapping[x + d][y] == "#"
                ):
                    count += 1

    return count


def part2(mapping):
    count = 0
    H, W = len(mapping), len(mapping[0])

    for x in range(H):
        for y in range(W):
            if mapping[x][y] != "#":
                continue

            for a in range(-H, H):
                for b in range(-W, W):
                    if a == 0 and b == 0:
                        continue

                    # displacement vector u = (a, b), perpendicular one will be (-b, a)
                    # p1 and p3 are perpendicular
                    # p2 and p4 are perpendicular
                    p1 = (x, y)
                    p2 = (x + a, y + b)
                    p3 = (x - b, y + a)
                    p4 = (x + a - b, y + a + b)

                    # make sure to only start with the lexicographically smallest tree
                    if p1 != min(p1, p2, p3, p4):
                        continue

                    if (
                        not is_in_bound(p2, H, W)
                        or not is_in_bound(p3, H, W)
                        or not is_in_bound(p4, H, W)
                    ):
                        continue

                    if (
                        mapping[p2[0]][p2[1]] == "#"
                        and mapping[p3[0]][p3[1]] == "#"
                        and mapping[p4[0]][p4[1]] == "#"
                    ):
                        count += 1

    return count


def driver():
    with open("input.txt", "r") as f:
        mapping = [list(line.strip()) for line in f]

    print(part1(mapping))
    print(part2(mapping))


if __name__ == "__main__":
    driver()
