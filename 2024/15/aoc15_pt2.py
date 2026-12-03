import time

with open('aoc15.text', 'r') as aoc_file:
    directions = {'<': (-1, 0), '^': (0, -1), '>': (1, 0), 'v': (0, 1)}
    wide = {'#':'##', '.':'..', 'O':'[]', '@':'@.'}
    robot_map = [list(line.rstrip()) for line in aoc_file]
    warehouse = []
    robot_moves = []
    for row in robot_map:
        warehouse_row = []
        for dot in row:
            if dot in wide:
                warehouse_row.extend(wide[dot])
            if dot in directions:
                robot_moves.append(dot)
        if len(warehouse_row) > 0:
            warehouse.append(warehouse_row)
    #for row in warehouse:
    #    print(*row)
    #print(*robot_moves)

    robot = (0, 0)
    for y, row in enumerate(warehouse):
        for x, pt in enumerate(row):
            if pt == '@':
                robot = (x, y)
    print('\033[2J\033[H')
    for move in robot_moves:
        # print('\033[2J\033[H')
        print('\033[H', end='')
        count = 0
        for row in warehouse:
            for pt in row:
                if pt == '[':
                    count += 1
                print(pt, end='')
            print()
        print(f"Boxes: {count} Next move {move}")
        # time.sleep(0.1)
        input()
        x, y = robot
        dx, dy = directions[move]
        nx, ny = x+dx, y+dy
        # print(warehouse[ny][nx])
        if warehouse[ny][nx] == '#':
            pass
        elif warehouse[ny][nx] == '.':
            warehouse[y][x] = '.'
            warehouse[ny][nx] = '@'
            robot = (nx, ny)
        elif warehouse[ny][nx] in ['[',']'] and dy == 0:
            px, py = nx+dx, ny+dy
            while warehouse[py][px] != '#':
                # print(px, py)
                if warehouse[py][px] == '.':
                    robot = (nx, ny)
                    bx, by = px-dx, py-dy
                    while warehouse[by][bx] != '@':
                        # print(bx, by)
                        warehouse[py][px] = warehouse[by][bx]
                        px, py = bx, by
                        bx, by = bx-dx, by-dy
                    warehouse[y][x] = '.'
                    warehouse[ny][nx] = '@'
                    break
                px, py = px+dx, py+dy
        elif warehouse[ny][nx] in ['[',']'] and dx == 0:
            px_l, px_r, py = nx, nx, ny+dy
            stack_r = [0]
            stack_l = [0]
            if warehouse[ny][nx] == '[':
                px_r += 1
                stack_r.append(1)
            else:
                stack_r.append(0)
            if warehouse[ny][nx] == ']':
                px_l -= 1
                stack_l.append(1)
            else:
                stack_l.append(0)
            hit_wall = warehouse[py][px_l] == '#' or warehouse[py][px_r] == '#'
            while hit_wall == False:
                print(px_l, px_r, py)
                found_space = True
                for px in range(px_l, px_r+1):
                    if warehouse[py][px] != '.':
                        found_space = False
                if found_space:
                    robot = (nx, ny)
                    by = py-dy
                    while by != ny:
                        print(px_l, px_r, py)
                        for px in range(px_l, px_r+1):
                            warehouse[py][px], warehouse[by][px] = warehouse[by][px], warehouse[py][px]
                        py = by
                        by = by-dy
                        px_l += stack_l.pop()
                        px_r -= stack_r.pop()
                    print(px_l, px_r, py)
                    for px in range(px_l, px_r+1):
                        warehouse[py][px] = warehouse[by][px]
                        warehouse[by][px] = '.'

                    warehouse[y][x] = '.'
                    warehouse[ny][nx] = '@'
                    break
                if warehouse[py][px_r] == '[':
                    px_r += 1
                    stack_r.append(1)
                elif warehouse[py][px_r] == ']':
                    stack_r.append(0)
                elif warehouse[py][px_r] == '.':
                    px_r -= 1
                    if warehouse[py][px_r] == '.':
                        px_r -= 1
                        stack_r.append(-2)
                    else:
                        stack_r.append(-1)
                else:
                    px_r -= 1
                    stack_r.append(-1)
                if warehouse[py][px_l] == ']':
                    px_l -= 1
                    stack_l.append(1)
                elif warehouse[py][px_l] == '[':
                    stack_l.append(0)
                elif warehouse[py][px_l] == '.':
                    px_l += 1
                    if warehouse[py][px_l] == '.':
                        px_l += 1
                        stack_l.append(-2)
                    else:
                        stack_l.append(-1)
                else:
                    px_l += 1
                    stack_l.append(-1)
                py = py+dy
                for px in range(px_l, px_r+1):
                    if warehouse[py][px] == '#':
                        hit_wall = True
    print('\033[2J\033[H')
    for row in warehouse:
        for pt in row:
            print(pt, end='')
        print()
    print()
    box_coordinates = 0
    for y, row in enumerate(warehouse):
        for x, pt in enumerate(row):
            if pt == '[':
                box_coordinates += 100*y+x
    print(f"Sum of all boxes' GPS coordinates (1554058) = {box_coordinates}")
