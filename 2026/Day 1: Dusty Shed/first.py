from collections import Counter
from math import prod

with open("puzzle_input") as ids_file:
    ids = Counter([int(n) for n in ids_file])
    common = [n for n in dict(ids.most_common(3))]
    print(prod(common))
