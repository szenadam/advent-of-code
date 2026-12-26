from collections import defaultdict
from math import isqrt
from typing import List

def main():
    with open("input.txt", "r") as f:
        connections = [i.strip() for i in f.readlines()]

    grid = get_middle_point(connections)
    print(list(grid.keys())[0])

    positions = place_lights(build_grid(connections))
    pins = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    x, y = find_light(positions, pins, "2026")
    print(f"{x},{y}")

    return 0

def get_middle_point(connections: List[str]):
    grid = build_grid(connections)

    while len(grid) != 1:
        # get all nodes that need to be removed
        nodes_to_remove = []
        for node_key in grid:
            values = grid[node_key]
            if len(values) == 2 or len(values) == 3:
                nodes_to_remove.append(node_key)

        # go through the to_remove list and remove those from the grid while updating the neighbors.
        for node_key in nodes_to_remove:
            if node_key in grid:
                for key_to_update in grid[node_key]:
                    grid[key_to_update].remove(node_key)
                grid.pop(node_key)

        nodes_to_remove = []
    return grid

def build_grid(connections: List[str]) -> defaultdict[set]:
    grid = defaultdict(set)
    for connection in connections:
        node_id, values = connection.split("-")
        for val in values.split(","):
            grid[val].add(node_id)
            grid[node_id].add(val)
    return grid


def place_lights(grid: defaultdict[set]) -> dict[set, tuple[int, int]]:
    size = isqrt(len(grid))
    corner = next(node for node in grid if len(grid[node]) == 2)
    positions = {corner: (0, 0)}

    # top row: walk along the edge, where lights have fewer than 4 connections
    row = [corner]
    for x in range(1, size):
        light = next(n for n in grid[row[-1]] if n not in positions and len(grid[n]) < 4)
        positions[light] = (x, 0)
        row.append(light)

    # other rows: the light below is the only unplaced neighbour of the light above
    for y in range(1, size):
        next_row = []
        for x, above in enumerate(row):
            light = next(n for n in grid[above] if n not in positions)
            positions[light] = (x, y)
            next_row.append(light)
        row = next_row

    return positions


# the 8 ways to rotate and flip a square
ORIENTATIONS = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]


def find_light(positions, pins, target):
    for orient in ORIENTATIONS:
        # slide the grid so that light 1 lands on its pin
        x, y = orient(*positions["1"])
        dx, dy = pins["1"][0] - x, pins["1"][1] - y

        def move(light):
            x, y = orient(*positions[light])
            return x + dx, y + dy

        # correct orientation if the other pins line up too
        if all(move(light) == pin for light, pin in pins.items()):
            return move(target)

if __name__ == "__main__":
    sample_input = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
    assert list(get_middle_point(sample_input).keys())[0] == "6"
    main()
