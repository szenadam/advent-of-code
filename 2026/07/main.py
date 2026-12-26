from collections import defaultdict
from fractions import Fraction
import re
from typing import Dict, List, Tuple, Union

# a multiplier or coordinate: whole numbers at first, fractions once we start dividing
Number = Union[int, Fraction]
# (multipliers, right side for x, right side for y)
Row = Tuple[Dict[str, Number], Number, Number]

def main() -> int:
    sample_input = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]

    instructions = sample_input

    with open("input.txt", "r") as f:
        instructions = [line.strip() for line in f.readlines()]


    # parse the input and collect all instructions into a dictionary
    points = parse_instructions(instructions)

    def calculate_point(point: tuple) -> tuple:
        """ Recursive function to calculate a point's coordinates. """
        # print(point)
        # base case: we have the coordinates for the point so we can return it.
        if len(point) == 2:
            return point

        # get "from" point's coordinates
        if point[0] == "from":
            origin = calculate_point(points[point[3]])
            x = point[1]
            y = point [2]
            point = (origin[0] + x, origin[1] + y)
        # get "between" point's coordinates
        elif point[0] == "between":
            point_a = calculate_point(points[point[1]])
            point_b = calculate_point(points[point[2]])
            point = ((point_a[0] + point_b[0]) // 2, (point_a[1] + point_b[1]) // 2)

        return point

    # turn every description into an equation, then solve all of them together
    coordinates = solve(build_rows(points))
    # coordinates maps each name to (x, y), the * prints them without the parentheses
    print("Part 1:", *coordinates["SHOVEL"])
    print("Part 2:", *coordinates["X"])
    
    return 0

def parse_instructions(instructions: List[str]) -> Dict[str, List[tuple]]:
    """ Parse input instructions. """
    points = defaultdict(list)
    for inst in instructions:
        if "at" in inst:
            point, x, y = re.search("([A-Z]+) is at (\\d+),(\\d+)", inst).groups()
            points[point].append((int(x), int(y)))
        elif "from" in inst:
            point, coord_x, coord_y, origin = re.search("([A-Z]+) is ([+-]\\d+),([+-]\\d+) from ([A-Z]+)", inst).groups()
            points[point].append(('from', int(coord_x), int(coord_y), origin))
        elif "between" in inst:
            point, point_a, point_b = re.search("([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", inst).groups()
            points[point].append(('between', point_a, point_b))
        else:
            raise ValueError("invalid instruction")
    return points

def build_rows(points: Dict[str, List[tuple]]) -> List[Row]:
    """
    Turn every description into a linear equation (a "row").

    A row is a tuple: (multipliers, right side for x, right side for y)
    For example "NP is +7,-216 from X" means:
        NP_x - X_x = 7
        NP_y - X_y = -216
    The multipliers are the same for x and y, so both fit in one row:
        ({'NP': 1, 'X': -1}, 7, -216)
    """
    rows = []
    for name, descriptions in points.items():
        # a location can be described more than once, each description is its own row
        for d in descriptions:
            if d[0] == "from":
                # name = origin + offset   =>   name - origin = offset
                _, dx, dy, origin = d
                rows.append(({name: 1, origin: -1}, dx, dy))
            elif d[0] == "between":
                # name = (a + b) / 2   =>   2*name - a - b = 0
                _, a, b = d
                rows.append(({name: 2, a: -1, b: -1}, 0, 0))
            else:
                # the coordinates are given: name = number
                x, y = d
                rows.append(({name: 1}, x, y))
    return rows

def eliminate(row: Row, name: str, pivot_row: Row) -> Row:
    """
    Subtract a multiple of pivot_row from row, so that name disappears from row.

    The multiplier of name in pivot_row is always 1 (solve() makes sure of that).
    For example, to eliminate A:
        row:                  2A + B = 10
        pivot_row:             A - C = 3
        row - 2 * pivot_row:  B + 2C = 4
    """
    coeffs, x, y = row
    p_coeffs, p_x, p_y = pivot_row

    # how many times pivot_row has to be subtracted to cancel name (2 in the example)
    factor = coeffs[name]

    # work on a copy, so the original row is not changed
    result = dict(coeffs)
    for n, c in p_coeffs.items():
        # a name that is missing from the row has a multiplier of 0
        result[n] = result.get(n, 0) - factor * c
        # a multiplier of 0 means the unknown is gone from the equation
        if result[n] == 0:
            del result[n]

    # whatever we do on the left side, we have to do on the right side too
    return result, x - factor * p_x, y - factor * p_y

def solve(rows: List[Row]) -> Dict[str, Tuple[Number, Number]]:
    """
    Gaussian elimination. Returns the coordinates of every location that can be determined.

    Each row is used to get rid of one unknown, called the "pivot" of that row.
    For example: a - b = 3 and a + b = 7
        row 1:  pivot is a                          a - b = 3
        row 2:  subtract row 1 to remove a          2b = 4
                scale it, pivot is b                b = 2
        row 1:  add row 2 to remove b               a = 5
    """
    # pivot name -> its row. These rows always follow two rules:
    #   - the multiplier of the pivot is 1
    #   - a pivot appears only in its own row, not in any other pivot row
    pivots = {}
    for row in rows:
        # 1. remove every unknown we already have a pivot row for
        #    (list() makes a copy of the names, because row changes inside the loop)
        for name in list(row[0]):
            if name in pivots:
                row = eliminate(row, name, pivots[name])

        coeffs, x, y = row
        if not coeffs:
            # everything cancelled out (0 = 0): this row follows from the earlier ones
            continue

        # 2. pick one remaining unknown (the first one, any would do) as the pivot,
        #    and divide the whole row by its multiplier so that it becomes 1
        pivot, factor = next(iter(coeffs.items()))
        # Fraction keeps values like 1/2 or 1/3 exact, floats could have rounding errors
        factor = Fraction(factor)
        row = ({n: c / factor for n, c in coeffs.items()}, x / factor, y / factor)

        # 3. remove the new pivot from all the earlier pivot rows, to keep the second rule
        for name, other in pivots.items():
            if pivot in other[0]:
                pivots[name] = eliminate(other, pivot, row)
        pivots[pivot] = row

    # A row with only its pivot left says "name = number", so that location is solved.
    # Rows with more unknowns left can't be determined from the input, so skip them.
    return {name: (x, y) for name, (coeffs, x, y) in pivots.items() if len(coeffs) == 1}


if __name__ == "__main__":
    
    main()
