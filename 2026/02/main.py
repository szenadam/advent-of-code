from collections import Counter

def main():

    with open("input.txt", "r") as f:
        program = f.readline().strip()

    # program = "rybryb"
    # program = "groovyyoyo"
    # program = "roygbvroygbvroygbv"

    assert calc_step_sum("roygbv") == 11
    assert calc_step_sum("vbgyor") == 30
    assert calc_step_sum("vvvvvv") == 35

    assert calc_new_program("vrvbvg") == "rvvvbg"
    assert calc_step_sum(calc_new_program("groovyyoyo")) == 55
    assert calc_step_sum(calc_new_program("roygbvroygbvroygbv")) == 103

    print(calc_step_sum(program))
    new_program = calc_new_program(program)
    print(calc_step_sum(new_program))

    return 0

def calc_new_program(program: str):
    """ Calculate the new program """
    order_str = "roygbv"
    counter = Counter(program)
    new_program = ""
    current_step = 0 # starting point always "r"
    while len(program) != len(new_program):
        if order_str[current_step] in counter and counter[order_str[current_step]] != 0:
            new_program += order_str[current_step]
            counter[order_str[current_step]] -= 1
        else:
            if current_step == 0:
                current_step = 5
            else:
                current_step = current_step - 1
    return new_program

def calc_step_sum(program: str) -> int:
    """ Calculate program """
    order = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    step_sum = 0
    current_step = 0
    for step in program:
        next_step = order.get(step)
        if current_step < next_step:
            step_sum += next_step - current_step
        elif current_step > next_step:
            step_sum += (next_step + 6) - current_step
        else:
            step_sum += 6
        current_step = next_step
    return step_sum


if __name__ == "__main__":
    main()
