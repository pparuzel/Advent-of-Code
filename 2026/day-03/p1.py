import sys

MAPS = sys.stdin.read().split("\n\n")
GRIDS = [m.rstrip().split("\n") for m in MAPS]

def count_squares(grid):
    count = 0
    height, width = len(grid), len(grid[0])
    for top in range(height - 1):
        for left in range(width - 1):
            if grid[top][left] != "#":
                continue
            for right in range(left + 1, width):
                if grid[top][right] != "#":
                    continue
                length = right - left
                if top + length >= height:
                    continue
                bottom = grid[top + length]
                count += bottom[left] == bottom[right] == "#"
    return count

for grid in GRIDS:
    print(count_squares(grid))
