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

    # program = "vvvvvv"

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

    return 0


if __name__ == "__main__":
    main()
