import copy
with open('aoc08.text', 'r') as aoc_file:
    antenna_map = [list(line.rstrip()) for line in aoc_file]
    new_antenna_map = copy.deepcopy(antenna_map)
    counter = 0
    for y, row in zip(range(len(antenna_map)), antenna_map):
        # print(y, row)
        for x, pos in zip(range(len(row)), row):
            if pos != '.' and pos != '#':
                for y2, row2 in zip(range(y, len(antenna_map)), antenna_map[y:]):
                    for x2, pos2 in zip(range(len(row2)), row2):
                        if pos2 == pos and x != x2 and y != y2:
                            an1_x = x+(x-x2)
                            an1_y = y+(y-y2)
                            an2_x = x2+(x2-x)
                            an2_y = y2+(y2-y)
                            # print(f"Pos {pos} {x},{y} -> {x2},{y2} = {abs(x-x2)},{abs(y-y2)}", end='')
                            if 0 <= an1_x < len(row) and 0 <= an1_y < len(antenna_map):
                                # print(f" | Antinode: {an1_x},{an1_y}", end='')
                                new_antenna_map[an1_y][an1_x] = '#'
                                counter += 1
                            if 0 <= an2_x < len(row) and 0 <= an2_y < len(antenna_map):
                                counter += 1
                                # print(f" | Antinode: {an2_x},{an2_y}", end='')
                                new_antenna_map[an2_y][an2_x] = '#'
                            #print()
    # print(counter)
    counter = 0
    for row in new_antenna_map:
        # print(row)
        for pos in row:
            if pos == '#':
                counter += 1
    print(counter)
