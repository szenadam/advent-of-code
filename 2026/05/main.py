import math
from typing import List

def main():

    with open("input.txt", "r") as f:
        instructions = f.readline().split(" ")
    result = get_all_three_step_numbers(instructions)
    total_result = get_all_four_step_numbers(instructions)
    print(sum(result))
    print(sum(total_result))

    return 0

def get_all_four_step_numbers(instructions: List[str]) -> set[int]:
    seen_so_far = {"0"}
    still_to_try = {"0"}
    while len(still_to_try) != 0:
        i = still_to_try.pop()
        for j in instructions:
            result = run_instruction(i, j)
            if len(result) > 4:
                result = i
            if result not in seen_so_far:
                seen_so_far.add(result)
                still_to_try.add(result)
    return {int(i) for i in seen_so_far}




def get_all_three_step_numbers(instructions: List[str]) -> set[int]:
    """ Get all numbers that can be generated from instructions. """
    nums = set()
    initial_display_value = "0"
    for i in instructions:
        first_result = run_instruction(initial_display_value, i)
        for j in instructions:
            second_result = run_instruction(first_result, j)
            for k in instructions:
                third_result = run_instruction(second_result, k)
                nums.add(int(third_result))
            nums.add(int(second_result))
        nums.add(int(first_result))
    return nums

def run_instruction(display: str, instruction: str) -> str:
    """ Run instruction on display value and return result. """
    instruction = instruction.replace("[", "").replace("]", "")
    result = ""
    if len(instruction) == 1:
        result = append_display(display, instruction)
    elif instruction[0] == "*":
        result = multiply_display(display, instruction[1:])
    elif instruction[0] == "/":
        result = divide_display(display, instruction[1:])
    elif "->" in instruction:
        target, val = instruction.split("->")
        result = replace_instances(display, target, val)
    elif "oct" in instruction:
        result = convert_to_octal(display)
    elif "bksp" in instruction:
        result = backspace(display)
    else:
        raise ValueError("Unknown instruction")
    return result

def append_display(display: str, val: str) -> str:
    """ Handle append instruction: [A] """
    if display == "0":
        return val
    else:
        return display + val

def multiply_display(display: str, val: str) -> str:
    """ Handle multiplication instruction: [*A] """
    if display == "0":
        return "0"
    else:
        return str(int(display) * int(val))

def divide_display(display: str, val: str) -> str:
    """ Handle division instruction (rounded down): [/A] """
    return str(math.floor(int(display) / int(val)))

def replace_instances(display: str, target: str, val: str) -> str:
    """ Handle replace instances instruction: [A->B] """
    return display.replace(target, val)

def convert_to_octal(display: str) -> str:
    """ Convert display to octal representation: [oct] """
    return oct(int(display)).replace("0o", "")

def backspace(display: str) -> str:
    """ Handle backspace instruction: [bksp] """
    if len(display) == 1:
        return "0"
    return display[:-1]


if __name__ == "__main__":
    assert append_display("0", "a") == "a"
    assert append_display("3", "3") == "33"
    assert multiply_display("0", "11") == "0"
    assert multiply_display("123", "11") == "1353"
    assert divide_display("117", "7") == "16"
    assert divide_display("16", "7") == "2"
    assert replace_instances("101", "1", "8") == "808"
    assert convert_to_octal("123") == "173"
    assert convert_to_octal("173") == "255"
    assert backspace("23") == "2"
    sample_instructions = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    assert sum(get_all_three_step_numbers(sample_instructions)) == 4268
    assert sum(get_all_four_step_numbers(sample_instructions)) == 35332647
    main()
