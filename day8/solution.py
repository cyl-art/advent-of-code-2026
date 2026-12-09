def solution(seed, pwd_start, pwd_len):
    first = pwd_start - 1
    last = first + pwd_len - 1

    # find which step writes each target pwd char
    sources = []
    length, k = len(seed), 1
    pos = first
    while pos <= last:
        if pos < length:
            sources.append(pos)
            pos += 1
            continue
        if pos < length + k:
            o = pos - length
            sources.append(2*k - 2 - o)  #reversed copy of S[k-1 : 2k-1]
            pos += 1
            continue
        length += k
        k += 1

    # build prefix up to the last char we need
    need = max(sources) + 1
    s, step = seed, 1
    while len(s) < need:
        s += s[step-1 : 2*step-1][::-1]
        step += 1
    return "".join(s[i] for i in sources)


def driver():
    with open("test-input.txt", "r") as f:
        instructions = [line.strip() for line in f]

    seed, pwd_start, pwd_len = instructions[0].split(" ")[1], int(instructions[1].split(" ")[2]), int(instructions[2].split(" ")[2])

    print(solution(seed, pwd_start, pwd_len))
    print(solution(seed, pwd_start+100000000000000, pwd_len))


if __name__ == "__main__":
    driver()
