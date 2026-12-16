from collections import Counter

with open("day-1-1-input.txt", "r") as f:
    ids = f.readlines()
    cnt_ids = Counter(ids)
    most_common_ids = cnt_ids.most_common(3)
    ans = 1
    for i, v in most_common_ids:
        ans *= int(i)
    print(ans)
