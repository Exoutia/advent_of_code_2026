from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])


def main():
    with open("./day-3-input.txt", "r") as f:
        map_of_forest = f.read().split("\n")[:-1]

    def check_if_part_of_square(top_left: Point, der: int = 141 - 1) -> int:
        side_len = der - max(top_left.x, top_left.y)
        row = top_left.x
        col = top_left.y
        total_square = 0
        for i in range(1, side_len + 1):
            if (
                map_of_forest[row + i][col] == "#"
                and map_of_forest[row][col + i] == "#"
                and map_of_forest[row + i][col + i] == "#"
            ):
                total_square += 1
        return total_square

    ans = 0
    for i, line_of_forest in enumerate(map_of_forest):
        for j, patch in enumerate(line_of_forest):
            if patch == "#":
                ans += check_if_part_of_square(Point(i, j), len(map_of_forest) - 1)
    print(ans)


main()
