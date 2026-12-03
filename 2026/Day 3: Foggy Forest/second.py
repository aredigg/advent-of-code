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
            for dy in range(max_sz - y):
                for dx in range(max_sz - x):
                    if max(dx, dy) > 0 and map[y + dy][x + dx] == tree:
                        pt1 = (x, y)
                        pt2 = (x + dx, y + dy)
                        pt3 = ((x + dx) - dy, (y + dy) + dx)
                        pt4 = (((x + dx) - dy) - dx, ((y + dy) + dx) - dy)
                        if (
                            (0 <= pt2[0] < max_sz and 0 <= pt2[1] < max_sz)
                            and (0 <= pt3[0] < max_sz and 0 <= pt3[1] < max_sz)
                            and (0 <= pt4[0] < max_sz and 0 <= pt4[1] < max_sz)
                            and (pt1[0] < pt4[0] or pt1[1] < pt4[1])
                        ):
                            # print("test", pt1, pt2, pt3, pt4, (dx, dy))
                            if (
                                map[pt3[1]][pt3[0]] == tree
                                and map[pt4[1]][pt4[0]] == tree
                            ):
                                # print(pt1, pt2, pt3, pt4, "d:", (dx, dy))
                                squares += 1
                            else:
                                # print("why", pt1, pt2, pt3, pt4, (dx, dy))
                                ...
print(squares)
