def solution(barcodes):
    count = 0

    for barcode in barcodes:
        for k in range(1, len(barcode) + 1):
            valid = True
            instructions = ["?"] * k
            for i in range(len(barcode)):
                if barcode[i] == "?":
                    continue

                if instructions[i % k] == "?":
                    instructions[i % k] = barcode[i]

                if barcode[i] != instructions[i % k]:
                    valid = False
                    break

            if valid:
                count += k
                break

    return count


def driver():
    with open("input.txt", "r") as f:
        barcodes = [line.strip() for line in f]
        barcode = ["".join(barcodes)]

    print(solution(barcodes))
    print(solution(barcode))


if __name__ == "__main__":
    driver()
