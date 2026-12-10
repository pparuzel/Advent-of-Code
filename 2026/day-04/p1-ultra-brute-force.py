import sys
from itertools import cycle, product


def is_matching(
    sub: str,
    pattern: str,
    sub_has_any: bool = False,
) -> bool:
    for c1, c2 in zip(pattern, cycle(sub)):
        if (
            c1 != c2 and
            c1 != "?" and
            (not sub_has_any or c2 != "?")
        ):
            break
    else:
        return True

acc = 0

for line in sys.stdin:
    line = line.rstrip()
    unique = set(line) - {"?"}
    if not unique:
        # rare case with all question marks
        acc += 1
        continue

    for i in range(len(line)):
        sub = line[:i + 1]

        if is_matching(sub, line, sub_has_any=True):
            num_marks = sub.count("?")
            if num_marks == 0:
                # we found a match
                acc += len(sub)
                break

            # len(unique) ** num_marks
            for prod in product(unique, repeat=num_marks):
                x = sub.replace("?", r"{}").format(*prod)
                if is_matching(x, line):
                    # we found a match
                    acc += len(x)
                    break
            else:
                continue
            break

print(acc)
