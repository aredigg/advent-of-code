import time
import shutil

def find_paths(map, start, end):
    dirs = [(1,0), (0,1), (-1,0), (0, -1)]
    paths = []
    visited = {}
    q = [(start, [start], 0, 0)]
    while q:
        position, previous, current_cost, current_direction = q.pop(0)
        if position == end:
            paths.append((previous, current_cost))
            continue
        if (position, current_direction) in visited and visited[(position, current_direction)] < current_cost:
            continue
        visited[(position, current_direction)] = current_cost
        for delta in [0, 1, -1]: # forward, right, left
            next_direction = (current_direction + delta) % len(dirs)
            x, y = position
            dx, dy = dirs[next_direction]
            nx, ny = x+dx, y+dy
            next = (nx, ny)
            if map[ny][nx] != '#' and next not in previous:
                if delta == 0:
                    q.append((next, previous + [next], current_cost + 1, next_direction))
                else:
                    q.append((position, previous, current_cost + 1000, next_direction))
                    #q.append((next, previous + [next], current_cost + 1001, next_direction))
    return paths


def read_aoc(filename):
    with open(filename, 'r') as aoc_file:
        input = aoc_file.read().splitlines()
        return input

def check_wall(map, x, y):
    if 0 <= x < len(map) and 0 <= y < len(map[0]) and map[y][x] == '#':
        return True
    return False

def get_box_drawing(left, right, above, below):
    if left and above and right and below:
        return '┼'
    elif above and right and below:
        return '├'
    elif above and left and below:
        return '┤'
    elif left and below and right:
        return '┬'
    elif left and above and right:
        return '┴'
    elif above and below:
        return '│'
    elif left and right:
        return '─'
    elif left and below:
        return '┐'
    elif left and above:
        return '┘'
    elif right and below:
        return '┌'
    elif right and above:
        return '└'
    elif above:
        return '╵'
    elif below:
        return '╷'
    elif left:
        return '╴'
    elif right:
        return '╶'
    return '▪'

def animate_route_on_map(map, route, frequency):
    sleep_time = 1/frequency
    rx, ry = len(map[0])-1, len(map)-1
    print('\033[2J\033[H')
    for step, position in enumerate(route):
        threshold = shutil.get_terminal_size((80, 20))
        print('\033[H', end='')
        px, py = position
        for y, row in enumerate(map):
            if y < threshold.lines-3:
                for x, plot in enumerate(row):
                    if x < threshold.columns-1:
                        if x == px and y == py:
                            print('☻', end='')
                        elif (x, y) in route:
                            print('⋅', end='')
                        elif plot == '#':
                            if x == 0 and y == 0:
                                print('╭', end='')
                            elif x == 0 and y == ry:
                                print('╰', end='')
                            elif x == rx and y == 0:
                                print('╮', end='')
                            elif x == rx and y == ry:
                                print('╯', end='')
                            else:
                                box_char = get_box_drawing(check_wall(map, x-1, y), check_wall(map, x+1, y), check_wall(map, x, y-1), check_wall(map, x, y+1))
                                print(box_char, end='')
                        else:
                            print(' ', end='')
                print()
        print(f"Map size {len(map[0])}x{len(map)} - position {px+1}x{py+1} - step {step+1}/{len(route)}", ' '*20)
        # print(threshold)
        time.sleep(sleep_time)


def main():
    maze = read_aoc('aoc16.text')
    start, end = (-1,-1), (-1,-1)
    for y, row in enumerate(maze):
        for x, plot in enumerate(row):
            if plot == 'S':
               start = (x, y)
            if plot == 'E':
                end = (x,y)
    paths = find_paths(maze, start, end)
    spots = set()
    lowest_cost = paths[0][1]
    lowest_paths = []
    for path, costs in paths:
        if costs < lowest_cost:
            lowest_cost = costs
    for path, costs in paths:
        if costs == lowest_cost:
            lowest_paths.append(path)
            for spot in path:
                spots.add(spot)
            animate_route_on_map(maze, path, 100)
    print(f"Advent of Code 2024 Part 1: Lowest Cost: {lowest_cost} Part 2: Spots = {len(spots)} ({len(lowest_paths)} paths)")

if __name__ == '__main__':
    main()
