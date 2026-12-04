import sys
from collections import Counter

# In reverse to maximize the distance between different colors
RCOLORS = "rvbgyo"

### Explanation (example: "groovyyoyo")
# Overcount the distances assuming each travel is 6
# len("groovyyoyo") * 6 == 60
# Ignoring duplicates calculate transition distances
#   groovyyoyo => rvgyo => rv, vg, gy, yo => 5, 4, 5, 5 => correction is 19
# Apply that correction to the recent travel as delta
#   5-6, 4-6, 5-6, 5-6 => -1, -2, -1, -1 => delta correction is -5
# Answer is 60 - 5 = 55

for line in sys.stdin:
    counts = Counter(line.rstrip())
    acc = counts.total() * 6

    delta = -1
    for color in RCOLORS:
        if counts[color] == 0:
            # We are getting one step further away
            delta -= 1
            continue

        # Apply delta and reset
        acc += delta
        delta = -1

    # Add 1 because travelling from 'r' to 'r' should not have been corrected
    print(acc + 1)
