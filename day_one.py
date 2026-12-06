

def parse_input() -> list:
    with open('input.txt') as file:
        data = []
        for r in file:
            data.append(int(r))
        return data

def solve(data: list, part_one: bool) -> None:
    inv = {}
    for e in data:
        if inv.get(e) is None:
            inv[e] = 1
        else:
            inv[e] += 1
    data = sorted(inv, key=inv.get, reverse=part_one)
    to_multiply = [data[0]]
    for i in range(1, len(data)):
        if len(to_multiply) == 3:
            break
        if data[i] != to_multiply[-1]:
            to_multiply.append(data[i])
    print(to_multiply)
    print(to_multiply[0] * to_multiply[1] * to_multiply[2])

def main():
    data = parse_input()
    solve(data, True)
    solve(data, False)

if __name__ == "__main__":
    main()

