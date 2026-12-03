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
                            an1_xd = x-x2
                            an1_yd = y-y2
                            an1_x = x
                            an1_y = y
                            while 0 <= an1_x < len(row) and 0 <= an1_y < len(antenna_map):
                                new_antenna_map[an1_y][an1_x] = '#'
                                an1_x += an1_xd
                                an1_y += an1_yd
                            an2_xd = x2-x
                            an2_yd = y2-y
                            an2_x = x2
                            an2_y = y2
                            while 0 <= an2_x < len(row) and 0 <= an2_y < len(antenna_map):
                                new_antenna_map[an2_y][an2_x] = '#'
                                an2_x += an2_xd
                                an2_y += an2_yd
    counter = 0
    for row in new_antenna_map:
        # print(row)
        for pos in row:
            if pos == '#':
                counter += 1
    print(counter)
