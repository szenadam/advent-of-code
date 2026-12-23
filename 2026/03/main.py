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

    with open("input.txt", "r") as f:
        lines = f.read()
    
    # Step 1: Convert input into a matrix
    matrix = convert_to_matrix(lines)

    # Step 2: Go from left to right, check the first tree, go to the right until the end of the line and whenever a tree is found check the same distance for the bottom left and bottom right points.
    square_count = count_squares(matrix)
    print(square_count) 
    return 0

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
