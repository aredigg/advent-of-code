tree = "#"
ground = "."
map = []
with open("puzzle_input") as map_file:
    map = map_file.read().splitlines()
max_sz = min(len(map), len(map[0]))
squares = 0
for y, row in enumerate(map):
    for x, pos in enumerate(row):
        if pos == tree:
            # print(x, y)
            for n in range(1, max_sz - max(x, y)):
                if (
                    map[y + n][x] == tree
                    and map[y + n][x + n] == tree
                    and row[x + n] == tree
                ):
                    # print(x, y, n)
                    squares += 1
print(squares)
