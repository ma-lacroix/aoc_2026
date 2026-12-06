
PATH = "roygbv"

def parse_input() -> list:
    with open('input.txt') as file:
        for r in file:
            data = [e for e in r]
        return data


def get_input_part_two(data: list) -> dict:
    inv = {}
    for d in data:
        if not inv.get(d):
            inv[d] = 0
        inv[d] += 1
    return inv


def get_best_paths() -> dict:
    best_inv = {}
    for i in range(len(PATH)):
        best_inv[PATH[i]] = [PATH[i]]
        curr = i - 1
        if curr < 0: curr = len(PATH) - 1
        while PATH[curr] != PATH[i]:
            if curr < 0: curr = len(PATH) - 1
            best_inv[PATH[i]].append(PATH[curr])
            curr -= 1
    return best_inv


def modify_data_part_two(data: list) -> list:
    best_paths = get_best_paths()
    p2_data = get_input_part_two(data)
    new_data = []
    curr_color = 'r'
    while curr_color != 'N/A':
        for e in best_paths.get(curr_color, []):
            if p2_data.get(e, 0) > 0:
                new_data.append(e)
                curr_color = e
                p2_data[e] -= 1
                break
        else:
            curr_color = 'N/A'
    return new_data


def solve(data: list, part_two: bool = False) -> None:
    steps = 0
    if part_two:
        data = modify_data_part_two(data)
    curr = 0
    for e in data:

        # some part two Shenenigans
        if part_two:
            if PATH[curr] == e: curr += 1
            if curr == len(PATH): curr = 0

        while PATH[curr] != e:
            steps += 1
            curr += 1
            if curr == len(PATH):
                curr = 0
        steps += 1
        curr += 1
        if curr == len(PATH):
            curr = 0
    if not part_two:
        print(steps - 1)
    else:
        print(steps)


def main():
    data = parse_input()
    # part 1
    solve(data)
    # part 2
    solve(data, True)


if __name__ == "__main__":
    main()

