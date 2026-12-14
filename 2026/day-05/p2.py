import sys
from collections import deque
from typing import Callable

type Op = Callable[[int], int]

def parse_operations() -> list[Op]:
    ops: list[Op] = []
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
            ops += [lambda a, b=int(button): a * 10 + b]

    return ops


def solve(ops: list[Op]) -> int:
    possible = set()
    pending = deque([0])
    while pending:
        current = pending.popleft()
        for op in ops:
            num = op(current)
            if num > 9999 or num in possible:
                continue
            possible.add(num)
            pending.append(num)

    return sum(possible)

ops = parse_operations()
print(solve(ops))
