from typing import List


def main():
    sample_input_1 = """
#...#
.....
.....
.....
#...#
"""
    sample_input_2 = """
.#..#
.....
.....
.#..#
.....
"""
    sample_input_3 = """
.....
.....
.##..
.##..
.....
"""
    sample_input_4 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
    sample_input_5 = """
#..#
.##.
.##.
#..#
"""
    sample_input_6 = """
#...#
.....
..#.#
.....
#.#.#
"""
    sample_input_7 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
    sample_input_8 = """
.##..
.##.#
.....
#.##.
..##.
"""
    sample_input_9 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
    sample_input_10 = """
#####
#####
#####
#####
#####
"""
    sample_input_11 = """
.#...
....#
.....
#....
...#.
"""
    sample_input_12 = """
..#..
.....
#...#
.....
..#..
"""
    sample_input_13 = """
....#..
.......
#......
.......
......#
.......
..#....
"""
    sample_input_14 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
    sample_input_15 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
    sample_input_16 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
    sample_input_17 = """
#######
#######
#######
#######
#######
#######
#######
"""
    assert count_squares(convert_to_matrix(sample_input_1)) == 1
    assert count_squares(convert_to_matrix(sample_input_2)) == 1
    assert count_squares(convert_to_matrix(sample_input_3)) == 1
    assert count_squares(convert_to_matrix(sample_input_4)) == 1
    assert count_squares(convert_to_matrix(sample_input_5)) == 2
    assert count_squares(convert_to_matrix(sample_input_6)) == 2
    assert count_squares(convert_to_matrix(sample_input_7)) == 2
    assert count_squares(convert_to_matrix(sample_input_8)) == 2
    assert count_squares(convert_to_matrix(sample_input_9)) == 5
    assert count_squares(convert_to_matrix(sample_input_10)) == 30
    assert count_all_squares(convert_to_matrix(sample_input_11)) == 1
    assert count_all_squares(convert_to_matrix(sample_input_12)) == 1
    assert count_all_squares(convert_to_matrix(sample_input_13)) == 1
    assert count_all_squares(convert_to_matrix(sample_input_14)) == 6
    assert count_all_squares(convert_to_matrix(sample_input_15)) == 6
    assert count_all_squares(convert_to_matrix(sample_input_16)) == 5
    assert count_all_squares(convert_to_matrix(sample_input_17)) == 196

    with open("input.txt", "r") as f:
        lines = f.read()
    
    # Step 1: Convert input into a matrix
    matrix = convert_to_matrix(lines)

    # Step 2: Go from left to right, check the first tree, go to the right until the end of the line and whenever a tree is found check the same distance for the bottom left and bottom right points.
    square_count = count_squares(matrix)
    print(square_count)
    all_square_count = count_all_squares(matrix)
    print(all_square_count)
    return 0

def count_all_squares(matrix: List[List[str]]):
    """ Count all squares, including rotated ones. """
    square_count = 0

    # Go thtough the whole matrix and collect all the trees coordinates
    tree_coords = []
    for row in range(len(matrix)):
        for col in range(len(matrix[row])):
            if matrix[row][col] == "#":
                tree_coords.append((row, col))

    # create a set for quick and dirty optimization
    tree_coords_set = set(tree_coords)
    
    # Go through the tree coordinates list and check each if it has matching corners
    for i in range(len(tree_coords)):
        for j in range(i + 1):
            if tree_coords[i] == tree_coords[j]:
                continue

            current_coord = tree_coords[i]
            next_coord = tree_coords[j]
            move_a, move_b = (next_coord[0] - current_coord[0], next_coord[1] - current_coord[1])
            bottom_right_corner = (next_coord[0] + move_b, next_coord[1] - move_a)  
            bottom_left_corner =  (bottom_right_corner[0] - move_a, bottom_right_corner[1] - move_b)
            if bottom_right_corner in tree_coords_set and bottom_left_corner in tree_coords_set:
                square_count += 1
    
    return square_count // 2

def count_squares(matrix: List[List[str]]):
    """ Count squares in a matrix. """
    square_count = 0
    
    for row in range(len(matrix)):
        for col in range(len(matrix[row])):
            # if the current element is a tree we have to find the next one to the right
            if matrix[row][col] == "#":
                next_column_in_row = col + 1
                while next_column_in_row != len(matrix[row]):
                    if matrix[row][next_column_in_row] == "#": # we have found a tree to the right, so we calculate the distance to the tree where we began.
                        distance = next_column_in_row - col
                        if row+distance < len(matrix) and matrix[row+distance][col+distance] == "#" and matrix[row+distance][col] == "#":
                            square_count += 1

                    next_column_in_row += 1
    
    return square_count

def convert_to_matrix(inp: str):
    """ Convert a list of lines into a 2D matrix. In this case the input is always and `n x n` matrix """
    lines = [i.strip() for i in inp.splitlines() if i != '']
    matrix = [[0] * len(lines[0]) for _ in range(len(lines)) ]            

    for i in range(len(lines)):
        for j in range(len(lines[i])):
            matrix[i][j] = lines[i][j]
    
    return matrix


if __name__ == "__main__":
    main()
