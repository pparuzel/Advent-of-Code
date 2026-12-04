import sys
from collections import defaultdict

COLORS = "roygbv"
DISTANCE = defaultdict(dict)

for i, c1 in enumerate(COLORS):
    for j, c2 in enumerate(COLORS):
        if i < j:
            DISTANCE[c1][c2] = j - i
        else:
            DISTANCE[c1][c2] = 6 + j - i

from pprint import pprint
pprint(DISTANCE)

for program in sys.stdin:
    acc = 0
    current = "r"
    for waypoint in program.rstrip():
        acc += DISTANCE[current][waypoint]
        current = waypoint
    print(acc)
