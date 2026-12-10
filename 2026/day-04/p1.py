import sys


acc = 0
for part in sys.stdin:
    line = part.strip()
    for shift in range(1, len(line) + 1):
        for i in range(shift):
            letters = set(line[i::shift]) - {"?"}
            if len(letters) > 1:
                break
        else:
            acc += shift
            break

print(acc)