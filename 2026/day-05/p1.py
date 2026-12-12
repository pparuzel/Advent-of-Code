import sys
from itertools import product
from typing import Callable

type Op = Callable[[int], int]

def parse_operations() -> list[Op]:
    ops: list[Op] = [(lambda num: num)]
    buttons = sys.stdin.read().strip().split(" ")
    for button in buttons:
        button = button.strip("[]")
        if button.startswith("*"):
            ops += [lambda a, b=int(button[1:]): a * b]
        elif button.startswith("/"):
            ops += [lambda a, b=int(button[1:]): a // b]
        elif "->" in button:
            old, new = button.split("->")
            ops += [lambda a, old=old, new=new: int(str(a).replace(old, new))]
        elif button == "oct":
            ops += [lambda a: int(oct(a)[2:])]
        elif button == "bksp":
            ops += [lambda a: int(str(a)[:-1] or 0)]
        else:
            ops += [lambda a, b=button: a * 10 + int(b)]

    return ops


def solve(ops: list[Op], n_pressed: int) -> int:
    possible = set()
    for ops in product(ops, repeat=n_pressed):
        num = 0
        for op in ops:
            num = op(num)
        possible |= {num}
    return sum(possible)


ops = parse_operations()
result = solve(ops, 3)
print(result)
