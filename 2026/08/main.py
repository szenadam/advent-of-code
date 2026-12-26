import math


def main():

    sample_result = get_password("abcde", 60, 8)
    print(sample_result)

    challenge_result = get_password("swbchgpd", 1267, 16)
    print(challenge_result)
    
    security_update = 100_000_000_000_000

    challenge_result = get_password("swbchgpd", 1267 + security_update, 16)
    print(challenge_result)


    return 0

def get_password(seed: str, pass_start: int, pass_length: int):
    password = ""
    for position in range(pass_start, pass_start + pass_length):
        password += trace_letter(seed, position)
    return password


def trace_letter(seed: str, position: int):
    """Hop back from copy to original until we land in the seed. Positions start at 1."""
    while position > len(seed):
        step = find_step(position, len(seed))
        position = source_position(position, step, len(seed))
    return seed[position - 1]


def find_step(position: int, seed_length: int):
    """The step that wrote this position: the smallest N that makes the string reach it."""
    added = position - seed_length  # letters needed beyond the seed
    # Smallest N where N * (N + 1) / 2 >= added
    return (math.isqrt(8 * added - 7) + 1) // 2


def source_position(position: int, step: int, seed_length: int):
    """The earlier position that this step copied the letter from."""
    length_before = seed_length + (step - 1) * step // 2
    offset = position - length_before  # 1 for the first letter this step wrote
    # The step reads positions step..2 * step - 1, last one first
    return 2 * step - offset


# Part 1 version: builds the whole string. Useful for checking the new one.
def get_password_naive(seed:str, pass_start: int, pass_length: int):
    s = seed

    password_start = pass_start
    password_length = pass_length

    i = 0
    while len(s) < password_start + password_length:
        result = s + s[i:i+(i+1)][::-1]
        s = result
        i += 1
    
    return s[password_start-1:password_start+password_length-1]


if __name__ == "__main__":
    main()
