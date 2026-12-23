from collections import Counter

def main():

    with open("input.txt", "r") as f:
        program = f.readline().strip()

    order = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    order_str = "roygbv"

    # program = "rybryb"
    # program = "groovyyoyo"
    # program = "roygbvroygbvroygbv"

    counter = Counter(program)


    calc_program(program, order)
    new_program = calc_new_program(program, counter, order_str)
    calc_program(new_program, order)

    return 0

def calc_new_program(program, counter, order_str):
    new_program = ""
    current_step = 0 # r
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

def calc_program(program, order):
    s = 0
    current_step = 0
    for step in program:
        next_step = order.get(step)
        if current_step < next_step:
            s += next_step - current_step
        elif current_step > next_step:
            s += (next_step + 6) - current_step
        else:
            s += 6
        current_step = next_step
    print(s)


if __name__ == "__main__":
    main()
