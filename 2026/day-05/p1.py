import sys
from itertools import product


BUTTONS = sys.stdin.read().strip().split(" ")
OPERATIONS = [(lambda num: num, "noop")]

for button in BUTTONS:
    button = button.strip("[]")
    if button.startswith("*"):
        OPERATIONS.append((lambda num, b=button: num * int(b[1:]), button))
    elif button.startswith("/"):
        OPERATIONS.append((lambda num, b=button: num // int(b[1:]), button))
    elif "->" in button:
        old, new = button.split("->")
        OPERATIONS.append((lambda num, old=old, new=new: int(str(num).replace(old, new)), f"{old}->{new}"))
    elif button == "oct":
        OPERATIONS.append((lambda num: int(oct(num)[2:]), button))
    elif button == "bksp":
        OPERATIONS.append((lambda num: int(str(num)[:-1] or 0), "<<<"))
    else:
        OPERATIONS.append((lambda num, b=button: num * 10 + int(b), f"{button}"))


def solve(n_pressed):
    possible = set()
    for ops in product(OPERATIONS, repeat=n_pressed):
        num = 0
        for op, label in ops:
            num = op(num)
        #     print(label, end=" ")
        # print(f" == {num}")
        possible |= {num}

    # print("\n".join(map(str, sorted(possible))))

    return sum(possible)


result = solve(3)
print(result)