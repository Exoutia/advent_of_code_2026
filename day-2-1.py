with open("./day-2-input.txt", "r") as f:
    ins = f.read()
    print(set(ins))
    ways = "roygbv"
    n = len(ways)
    start = 0
    total_distance = 0
    for i in ins:
        if i not in ways:
            continue
        next_char = (start + 1) % n
        total_distance += 1
        while ways[next_char] != i:
            next_char = (next_char + 1) % n
            total_distance += 1
        start = next_char
    print(total_distance)
