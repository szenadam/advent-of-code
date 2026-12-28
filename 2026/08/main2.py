seed, *nums = (line.split()[-1] for line in open('input.txt'))
def main():
    start, length = map(int, nums)

    for start in start, start+100000000000000:
        print(''.join(map(letter, range(start, start+length))))

    return 0

# We try to find the letter at index p. Because generating
# the complete string is infeasible, we trace index p back
# to its initial position in the seed string.
def letter(p, l=len(seed)):

    # While index p still points outside the original seed,
    # we keep tracing it back.

    while p > l:

        # Shift the index into only the appended chunks.

        p = p - l

        # Chunk c has length c, so the first c chunks have
        # a total of c*(c+1)/2 letters. To find the c that
        # matches our current p, we simply invert it.

        c = round((2*p) ** 0.5)

        # The chunks were reversed before appending, so we
        # correct for that when computing previous p.

        p = c * (c+1) // 2 - p + c

    # We have found the original position of p in the seed.
    # Return the letter that it points to.

    return seed[p - 1]


if __name__ == "__main__":
    main()
