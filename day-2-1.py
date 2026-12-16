WAYS = "roygbv"
N = len(WAYS)
IDX = {c: i for i, c in enumerate(WAYS)}
with open("./day-2-input.txt", "r") as f:
    ins = f.readline()[:-1]
    pos = IDX["r"]
    total_distance = 0
    for ch in ins:
        tar = IDX[ch]
        total_distance += ((tar - pos) % N) or N
        pos = tar
    print(total_distance)
