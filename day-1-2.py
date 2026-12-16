from collections import Counter

with open("day-1-1-input.txt", "r") as f:
    ids = f.readlines()
    cnt_ids = Counter(ids)
    least_common_ids = sorted(cnt_ids.items(), key=lambda x: x[1])[:3]
    ans = 1
    for i, v in least_common_ids:
        ans *= int(i)
    print(ans)
