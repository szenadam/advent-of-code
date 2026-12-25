from collections import defaultdict
from typing import List

def main():
    with open("input.txt", "r") as f:
        connections = [i.strip() for i in f.readlines()]

    grid = get_middle_point(connections)
    print(list(grid.keys())[0])

    return 0

def get_middle_point(connections: List[str]):
    grid = defaultdict(set)
    # build the grid
    for connection in connections:
        node_id, values = connection.split("-")
        values = values.split(",")
        # connections are two way
        for val in values:
            grid[val].add(node_id)
            grid[node_id].add(val)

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


if __name__ == "__main__":
    sample_input = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
    assert list(get_middle_point(sample_input).keys())[0] == "6"
    main()
