import sys
from collections import defaultdict

graph: dict[str, set[str]] = defaultdict(set[str])

# Build full graph connections
for line in sys.stdin:
    lhs, rhs = line.rstrip().split("-")
    lhs = lhs.strip()
    for each in rhs.split(","):
        graph[lhs].add(each)
        graph[each].add(lhs)


# Find the borders
to_visit: set[str] = set()
perimeter: set[str] = set()
for name, neighbors in graph.items():
    if len(neighbors) < 4:
        perimeter.add(name)
    else:
        to_visit.add(name)


# Find neighbors of the perimeter except the visited nodes
# Neighbors become the new perimeter - rinse & repeat
next_to_visit: set[str] = set()
next_perimeter: set[str] = set()
while True:
    while to_visit:
        name = to_visit.pop()
        neighbors = graph[name]
        if neighbors & perimeter:
            next_perimeter.add(name)
        else:
            next_to_visit.add(name)
    if len(next_perimeter) == 1:
        # The middle is always alone
        print(next_perimeter.pop())
        break
    to_visit = next_to_visit
    perimeter = next_perimeter
    next_to_visit = set()
    next_perimeter = set()
