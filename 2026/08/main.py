def main():

    sample_result = get_password("abcde", 60, 8)
    print(sample_result)

    challenge_result = get_password("swbchgpd", 1267, 16)
    print(challenge_result)

    return 0

def get_password(seed:str, pass_start: int, pass_length: int):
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
