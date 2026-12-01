import sys
from collections import Counter

occurrences = Counter(map(int, sys.stdin.readlines()))
(first, _), (second, _), (third, _) = occurrences.most_common()[-3::]

print(first * second * third)
