def solution(id_list, func):
    freq_map = {}
    for entry in id_list:
        freq_map[entry] = freq_map.get(entry, 0) + 1

    top1_key, _ = func(freq_map.items(), key=lambda item: (item[1], item[0]))
    del freq_map[top1_key]

    top2_key, _ = func(freq_map.items(), key=lambda item: (item[1], item[0]))
    del freq_map[top2_key]

    top3_key, _ = func(freq_map.items(), key=lambda item: (item[1], item[0]))
    del freq_map[top3_key]

    return top1_key * top2_key * top3_key


def driver():
    with open("input.txt", "r") as f:
        id_list = [int(line.strip()) for line in f]

    print(solution(id_list, max))
    print(solution(id_list, min))


if __name__ == "__main__":
    driver()