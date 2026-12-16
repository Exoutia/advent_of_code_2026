from collections import Counter

WAYS = "roygbv"
N = len(WAYS)
IDX = {c: i for i, c in enumerate(WAYS)}


def forward_dist(from_idx: int, to_idx: int) -> int:
    # 1..6 forward steps along the repeating 6-waypoint cycle
    return ((to_idx - from_idx) % N) or N


def solve_part_one(program: str) -> int:
    pos = IDX["r"]
    total = 0
    for ch in program:
        target = IDX[ch]
        total += forward_dist(pos, target)
        pos = target
    return total


def solve_part_two(program: str) -> int:
    counts = Counter(program)
    pos = IDX["r"]
    total = 0

    for _ in range(len(program)):
        best_ch = max(
            (ch for ch, rem in counts.items() if rem > 0),
            key=lambda ch: forward_dist(pos, IDX[ch]),
        )
        target = IDX[best_ch]
        total += forward_dist(pos, target)
        counts[best_ch] -= 1
        pos = target

    return total


def main() -> None:
    with open("./day-2-input.txt", "r", encoding="utf-8") as f:
        program = "".join(ch for ch in f.read() if ch in IDX)

    print("Part 1:", solve_part_one(program))
    print("Part 2:", solve_part_two(program))


if __name__ == "__main__":
    main()
