import unittest

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)

SHAPES = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def main():
    with open("input.txt") as f:
        matrix = parse(f.read())

    repair(matrix)
    print(print_time(matrix))


def parse(text):
    return [list(line.strip()) for line in text.strip().splitlines()]


def tile_at(matrix, row, col):
    """The tile at a position, treating everything off the board as a wall."""
    if 0 <= row < len(matrix) and 0 <= col < len(matrix[0]):
        return matrix[row][col]
    return "#"


def fits(matrix, row, col, shape):
    """True if the shape agrees with every known neighbour."""
    for direction in (UP, DOWN, LEFT, RIGHT):
        dr, dc = direction
        neighbour = tile_at(matrix, row + dr, col + dc)
        if neighbour == ".":
            continue  # unknown, so it can't contradict anything

        # Walls aren't in SHAPES, so they connect to nothing
        neighbour_connects = (-dr, -dc) in SHAPES.get(neighbour, set())
        shape_connects = direction in SHAPES[shape]
        if neighbour_connects != shape_connects:
            return False
    return True


def repair(matrix):
    """Fill in every deducible trace, in place."""
    changed = True
    # A new trace can make its neighbours deducible, so repeat until nothing changes
    while changed:
        changed = False
        for row, line in enumerate(matrix):
            for col, tile in enumerate(line):
                if tile != ".":
                    continue
                shapes = [shape for shape in SHAPES if fits(matrix, row, col, shape)]
                if len(shapes) == 1:
                    matrix[row][col] = shapes[0]
                    changed = True


def print_time(matrix):
    return sum(
        PRINT_TIMES[tile] * (1 + row + 1000 * col)
        for row, line in enumerate(matrix)
        for col, tile in enumerate(line)
        if tile in PRINT_TIMES
    )


class Day9Tests(unittest.TestCase):
    def check(self, damaged, repaired, time):
        matrix = parse(damaged)
        repair(matrix)
        self.assertEqual(matrix, parse(repaired))
        self.assertEqual(print_time(matrix), time)

    def test_tiny(self):
        board = """F-7
        |#|
        L-J"""
        self.check(board, board, 50104)

    def test_small(self):
        self.check(
            """...#..
            ......
            F...F.
            L..7..
            ......
            ...#..""",
            """F-7#F7
            L.....
            F..JF.
            L..7..
            F.....
            L-J#LJ""",
            290521,
        )

    def test_large(self):
        self.check(
            """..........
            .|.F..|...
            ..|....-..
            ...L.F-..J
            L...#...-.
            .....-...|
            ..7#L..|..
            |.........
            ..||..-.-.
            ..........""",
            """F7F-.....7
            |||F..|L..
            ..||FJL-..
            ...LJF-..J
            L..7#L..-7
            F..JF-.F7|
            |F7#L..|||
            |||F...JLJ
            ||||..---7
            LJLJL----J""",
            1853455,
        )


if __name__ == "__main__":
    main()
