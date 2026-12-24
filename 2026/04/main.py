from typing import List


def main():
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]

    assert is_row_broken("r?g") == True
    assert is_row_broken("?r??rg?") == True
    assert is_row_broken("r?r") == False
    assert is_row_broken("???") == False
    assert length_works("??bg?v??", 1) == False
    assert length_works("??bg?v??", 2) == False
    assert length_works("??bg?v??", 3) == False
    assert length_works("??bg?v??", 4) == True
    assert shortest_working_instruction_length("??bg?v??") == 4
    assert shortest_working_instruction_length("rgbrgbrgbr") == 3
    assert shortest_working_instruction_length("?rv") == 2
    assert shortest_working_instruction_length("o??v???y") == 5
    assert shortest_working_instruction_length("??bg?v??") == 4
    assert shortest_working_instruction_length("??b?????") == 1

    total = get_total_length(lines)
    print(total)

    total_for_big_barcode = get_total_of_big_barcode(lines)
    print(total_for_big_barcode)

    return 0

def get_total_of_big_barcode(barcodes: List[str]) -> int:
    barcode = "".join(barcodes)
    return shortest_working_instruction_length(barcode)


def get_total_length(barcodes: List[str]) -> int:
    """ Get total number of instructions length from input barcodes. """
    total = 0
    for barcode in barcodes:
        total += shortest_working_instruction_length(barcode)
    return total

def shortest_working_instruction_length(barcode: str) -> int:
    """ Get the shortest length of instructions a barcode can work with. """
    s = 1
    while not length_works(barcode, s):
        s += 1
    return s

def length_works(barcode: str, length: int) -> bool:
    """ Check if the length works for a barcode. """
    for i in range(length):
        if is_row_broken(barcode[i::length]):
            return False
    return True

def is_row_broken(row: str) -> bool:
    """ Is the row broken. 
    Remove question marks and see if the 
    """
    sanitizes_row = row.replace("?", "")
    uniq_chars_only = set(sanitizes_row) 
    return not (len(uniq_chars_only) == 1 or len(uniq_chars_only) == 0)

if __name__ == "__main__":
    main()
