def main():
    with open("./day-3-input.txt", "r") as f:
        map_of_forest = [line.rstrip("\r\n") for line in f if line.rstrip("\r\n")]

    max_offset = len(map_of_forest) - 1
    seen_squares: set[tuple[tuple[int, int], ...]] = set()

    def collect_squares_from_anchor(row: int, col: int) -> None:
        for i in range(1, max_offset + 1):
            for j in range(i + 1):
                dr = j
                dc = i - j

                p0 = (row, col)
                p1 = (row + dr, col + dc)
                p2 = (row + dr - dc, col + dc + dr)
                p3 = (row - dc, col + dr)

                corners = (p0, p1, p2, p3)
                in_bounds = all(
                    0 <= r <= max_offset and 0 <= c <= max_offset for r, c in corners
                )
                if not in_bounds:
                    continue

                if all(map_of_forest[r][c] == "#" for r, c in corners):
                    seen_squares.add(tuple(sorted(corners)))

    for i, line_of_forest in enumerate(map_of_forest):
        for j, patch in enumerate(line_of_forest):
            if patch == "#":
                collect_squares_from_anchor(i, j)

    print(len(seen_squares))


main()
