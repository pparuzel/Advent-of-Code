import sys
from collections import defaultdict, deque
from itertools import product

graph = defaultdict(set)

# Build full graph connections
for line in sys.stdin:
    lhs, rhs = line.rstrip().split("-")
    lhs = lhs.strip()

    for node in rhs.split(","):
        graph[lhs].add(node)
        graph[node].add(lhs)


def bfs(start: str) -> dict[str, int]:
    """Distances from `start` to any point."""
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


# Find any corner and distances from it
corners = {node for node, neighbors in graph.items() if len(neighbors) == 2}
left_corner = next(iter(corners))
dist_left = bfs(left_corner)

# Next, find adjacent corner (this way we can pinpoint coordinates of any point)
right_corner = min(corners - {left_corner}, key=lambda k: dist_left[k])
dist_right = bfs(right_corner)

# How can we pinpoint coordinates from two adjacent corners?
# |----len----|
# A - b - c - D
# |   |   |   |
# e - f - g - h
# |   |   |   |
# i - j - K - l
#
# Find two adjacent corners: {A, D}
# Take any point, for example `K`
# Calculate distances from those corners (i.e. `A` and `D`)
# Grid length: len = dist_a(D) = dist_d(A)
# dist_a(K) = row + col
# dist_d(K) = row + (len - col)
# dist_a + dist_d = 2*row + len
# dist_a - dist_d = 2*col - len
# Then, solve for `row` and `col`

length = dist_left[right_corner]
coords = {
    node: (
        (dist_left[node] + dist_right[node] - length) // 2
        + (dist_left[node] - dist_right[node] + length) // 2 * 1j
    )
    for node in graph
}

# To solve this we need to find the transformation:
# Identity, rotations 90/180/270, flip x-axis/y-axis, flip 2 diagonals
# That's 8 cases but complex numbers can define those through two operations:
# a) multiplication b) conjugation
anchors = {
    "1": 47 + 30j,
    "2": 29 + 59j,  # ignored, "1" and "3" are sufficient
    "3": 56 + 35j,
}

# Vector for the anchor space
vec_anchor = anchors["3"] - anchors["1"]
# Vector for our grid space
vec_grid = coords["3"] - coords["1"]

for rotation, flip in product((1, 1j, -1, -1j), (True, False)):
    transformed = lambda z: rotation * (z.conjugate() if flip else z)
    if transformed(vec_grid) == vec_anchor:
        translation = anchors["1"] - transformed(coords["1"])
        answer = transformed(coords["2026"]) + translation
        print(answer)
        break
