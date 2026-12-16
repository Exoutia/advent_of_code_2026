from collections import Counter
from pprint import pprint as print

with open("./day-2-input.txt", "r") as f:
    ways = "roygbv"
    n = len(ways)
    ways_ind = {v: i for i, v in enumerate(ways)}

    dist_mat = {
        v: {
            v1: abs(j - ways_ind[v1])
            if (j - ways_ind[v1]) < 0
            else n - (j - ways_ind[v1])
            for i, v1 in enumerate(ways)
        }
        for j, v in enumerate(ways)
    }
    print(dist_mat)

    ins = f.read()
    # ins = "rybryb"
    cnt = Counter(ins)
    visited = set()
    key = "r"
    rem_chars = list(cnt.keys())

    arr = ""
    while rem_chars:
        val = ("0", 0)
        for i in rem_chars:
            tmp = dist_mat[key].get(i, -1)
            if tmp > val[1]:
                val = i, tmp
        print(val)
        if val[0] == "0":
            break
        key = val[0]
        arr += key * cnt[key]
        rem_chars.remove(val[0])

    ins = arr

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
