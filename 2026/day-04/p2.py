import sys


def solve(line: str) -> int:
    for shift in range(1, len(line) + 1):
        for i in range(shift):
            letters = set(line[i::shift]) - {"?"}
            if len(letters) > 1:
                break
        else:
            return shift


# Gather all at once
line = "".join(part.strip() for part in sys.stdin)
print(solve(line))
