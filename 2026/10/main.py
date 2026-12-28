from collections import deque

def main():
    sample_input = """###################
    #@#...#@....#@....#
    #.#.#.#.###.#.#####
    #...#.#.#.#.#.#...#
    #.#####.#.#.#.#.#.#
    #....S#...#S#...#S#
    ###################"""

    grids = [[line.strip() for line in block.split("\n")]
        for block in sample_input.split("\n\n")]


    with open("input.txt", "r") as f:
        grids = [[line.strip() for line in block.split("\n")]
            for block in f.read().split("\n\n")]

    # bfs search
    total_product = 1
    for grid in grids:
        open_cells = { ( x, y ): cell
            for y, row in enumerate( grid )
            for x, cell in enumerate( row.strip( '\n' ) )
            if cell != '#' }

        robots = { ( x, y )
            for ( x, y ), cell in open_cells.items()
            if cell == '@' }

        distance_sum = 0
        for robot in robots:
            queue = [ ( robot, 0 ) ]
            visited = { robot }
            while queue:
                ( x, y ), distance = queue.pop( 0 )
                if open_cells[ ( x, y ) ] == 'S':
                    distance_sum += distance
                    break
                for neighbor in ( ( x - 1, y ), ( x, y - 1 ), ( x, y + 1 ), ( x + 1, y ) ):
                    if neighbor in open_cells and neighbor not in visited:
                        queue.append( ( neighbor, distance + 1 ) )
                        visited.add( neighbor )
        total_product *= distance_sum

    print( total_product )

    return 0


if __name__ == "__main__":
    main()
