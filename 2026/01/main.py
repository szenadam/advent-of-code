from collections import Counter
from functools import reduce

def main():
    # Part 1
    with open("input-1.txt") as f:
        data = [int(d.strip()) for d in f.readlines()]

    counter = Counter(data)
    three_most_common = [i[0] for i in counter.most_common(3)]
    print(reduce(lambda x,y: x*y, three_most_common, 1))

    # Part 2

    three_least_common = [i[0] for i in sorted(counter.items(), key=lambda x: x[1])[0:3]]
    print(reduce(lambda x,y: x*y, three_least_common, 1))
    

    return 0


if __name__ == "__main__":
    main()
