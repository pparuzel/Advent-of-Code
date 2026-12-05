import sys

MAPS = sys.stdin.read().split("\n\n")
GRIDS = [m.rstrip().split("\n") for m in MAPS]

def square_points(point_a: complex, point_b: complex) -> tuple[complex, complex]:
    vector = point_b - point_a
    point_c = point_b + vector * -1j
    return (point_c, point_c - vector)


for grid in GRIDS:
    count = 0
    height, width = len(grid), len(grid[0])
    for top in range(height - 1):
        for left in range(width - 1):
            if grid[top][left] != "#":
                continue
            for mid in range(top, height):
                for right in range(left + 1, width):
                    if grid[mid][right] != "#":
                        continue
                    p1, p2 = square_points(top + 1j * left, mid + 1j * right)
                    x1, y1 = int(p1.real), int(p1.imag)
                    x2, y2 = int(p2.real), int(p2.imag)
                    if (
                        not (0 <= x1 < height) or
                        not (0 <= y1 < width) or
                        not (0 <= x2 < height) or
                        not (0 <= y2 < width)
                    ):
                        continue
                    count += grid[x1][y1] == "#" and grid[x2][y2] == "#"
    print(count)
