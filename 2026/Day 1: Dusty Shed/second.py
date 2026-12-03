from collections import Counter
from heapq import nsmallest
from math import prod
from operator import itemgetter

with open("puzzle_input") as ids_file:
    ids = Counter([int(n) for n in ids_file])
    common = [n for n in dict(nsmallest(3, ids.items(), itemgetter(1)))]
    print(common)
    print(prod(common))
