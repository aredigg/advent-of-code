
with open('aoc15.text', 'r') as aoc_file:
    directions = {'<': (-1, 0), '^': (0, -1), '>': (1, 0), 'v': (0, 1)}
    robot_map = [list(line.rstrip()) for line in aoc_file]
    warehouse = []
    robot_moves = []
    for row in robot_map:
        warehouse_row = []
        for dot in row:
            if dot in "#.O@":
                warehouse_row.append(dot)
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
    for move in robot_moves:
        for row in warehouse:
            print(*row)
        print()
        print(f"Move {move}")
        x, y = robot
        dx, dy = directions[move]
        nx, ny = x+dx, y+dy
        if warehouse[ny][nx] == '#':
            pass
        elif warehouse[ny][nx] == '.':
            warehouse[y][x] = '.'
            warehouse[ny][nx] = '@'
            robot = (nx, ny)
        elif warehouse[ny][nx] == 'O':
            px, py = nx+dx, ny+dy
            while warehouse[py][px] != '#':
                print(px, py)
                if warehouse[py][px] == '.':
                    robot = (nx, ny)
                    bx, by = px-dx, py-dy
                    while warehouse[by][bx] != '@':
                        print(bx, by)
                        warehouse[py][px] = warehouse[by][bx]
                        bx, by = bx-dx, by-dy
                    warehouse[y][x] = '.'
                    warehouse[ny][nx] = '@'
                    break
                px, py = px+dx, py+dy
    for row in warehouse:
        print(*row)
    box_coordinates = 0
    for y, row in enumerate(warehouse):
        for x, pt in enumerate(row):
            if pt == 'O':
                box_coordinates += 100*y+x
    print(f"Sum of all boxes' GPS coordinates = {box_coordinates}")
