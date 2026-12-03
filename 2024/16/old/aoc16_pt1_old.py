import time
with open('aoc16-test.text') as aoc_file:
    map = [list(line.rstrip()) for line in aoc_file]
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)] # clockwise from E -> S -> W -> N
    S = (-1, -1)
    E = (-1, -1)
    walls, roads = 0, 0
    for y, row in enumerate(map):
        for x, pt in enumerate(row):
            if pt == 'E':
                E = (x, y)
            if pt == 'S':
                S = (x, y)
            if pt == '#':
                walls += 1
            if pt == '.':
                roads += 1
    print(f"AOC 16: Start at {S} and end at {E}. Map is {len(map[0])}x{len(map)}, {walls} walls, {roads} roads.")
    routes = []
    route = []
    visited = [[False for x in range(len(map[0]))] for y in range(len(map))]
    visited_counter = 0
    position = S
    direction = 0
    temp_counter = roads*2
    print('\033[2J\033[H')
    sleep_time = 0.1
    while visited_counter < roads+2:
        print('\033[H')
        px, py = position
        visited_counter = 0
        for y, row in enumerate(map):
            for x, pt in enumerate(row):
                if x == px and y == py:
                    print('@', end='')
                elif visited[y][x]:
                    visited_counter += 1
                    print('*', end='')
                else:
                    print(pt, end='')
            print()
        if temp_counter > 0:
            temp_counter -= 1
        else:
            print("Counter exhausted................")
            exit()
        time.sleep(sleep_time)
        x, y = position
        visited[y][x] = True
        dx, dy = directions[direction]
        nx, ny = x+dx, y+dy
        print("Attempting move to ", nx, ny, direction, ' '*20)
        if map[ny][nx] == '.' and visited[ny][nx] == False:
            route.append((x, y))
            print("Move:", x, y, ' '*20)
            position = nx, ny
        elif map[ny][nx] == '#' or visited[ny][nx] == True:
            backtrack = True
            for tries in [1, -1]:
                print("Try turning to:", direction + tries, ' '*20)
                time.sleep(sleep_time)
                new_direction = (direction + tries) % len(directions)
                dx, dy = directions[new_direction]
                nx, ny = x+dx, y+dy
                if map[ny][nx] == '.' and visited[ny][nx] == False:
                    print("Turning:", direction, new_direction, ' '*20)
                    route.append((direction,))
                    direction = new_direction
                    route.append((direction,))
                    backtrack = False
                    break
            while backtrack:
                if len(route) == 0:
                    direction = 0
                    break
                pop = route.pop()
                print("Backtracking:", pop, ' '*20)
                time.sleep(sleep_time)
                if len(pop) == 2:
                    position = pop
                if (len(pop)) == 1:
                    direction = pop[0]
                    backtrack = False
        elif map[ny][nx] == 'E':
            route.append((x, y))
            print("Completed!", ' '*20)
            position = nx, ny
            routes.append(route)
        else:
            print("Not implemented")
            exit()
    print(routes)
