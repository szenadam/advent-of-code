import re
from typing import List

def main():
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

    def calculate_point(point: tuple):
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
    
    print(calculate_point(points['SHOVEL']))
    
    return 0

def parse_instructions(instructions: List[str]):
    """ Parse input instructions. """
    points = dict()
    for inst in instructions:
        if "at" in inst:
            point, x, y = re.search("([A-Z]+) is at (\\d+),(\\d+)", inst).groups()
            points[point] = (int(x), int(y))
        elif "from" in inst:
            point, coord_x, coord_y, origin = re.search("([A-Z]+) is ([+-]\\d+),([+-]\\d+) from ([A-Z]+)", inst).groups()
            points[point] = ('from', int(coord_x), int(coord_y), origin)
        elif "between" in inst:
            point, point_a, point_b = re.search("([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", inst).groups()
            points[point] = ('between', point_a, point_b)
        else:
            raise ValueError("invalid instruction")
    return points


if __name__ == "__main__":
    
    main()
