"""Team count followed by unique participant IDs.

Run python app.py --demo or python app.py < input.txt
Example input:
2 A B C D E
"""
import sys


EXAMPLE = "2 A B C D E"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    from random import shuffle
    size = int(words[0])
    ids = words[1:]
    require(1 <= size <= len(ids) == len(set(ids)))
    shuffle(ids)
    for i in range(size):
        print("Team", i+1, *ids[i::size])


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
