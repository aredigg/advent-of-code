import heapq
import time, shutil

def manhattan_distance(a, b):
    ax, ay = a
    bx, by = b
    return abs(ax - bx) + abs(ay - by)

def a_star_search(map, start, end):
    dirs = [(1,0), (0,1), (-1,0), (0, -1)]
    turn_cost = 0
    pq = []
    heapq.heappush(pq, (0, start, 0))
    previous = {}
    accumulated_cost = {start: 0}
    while pq:
        priority, current, current_direction = heapq.heappop(pq)
        if current == end:
            break
        for direction_delta in [0, 1, -1]: # forward, right, left
            next_direction = (current_direction + direction_delta) % len(dirs)
            x, y = current
            dx, dy = dirs[next_direction]
            nx, ny = x+dx, y+dy
            if not (0 <= nx < len(map[0]) and 0 <= ny < len(map)) or map[ny][nx] == '#':
                continue
            next = (nx, ny)
            new_cost = accumulated_cost[current] + 1
            if direction_delta != 0:
                new_cost += turn_cost
            if next not in accumulated_cost or new_cost < accumulated_cost[next]:
                accumulated_cost[next] = new_cost
                priority = new_cost + manhattan_distance(end, next)
                heapq.heappush(pq, (priority, next, next_direction))
                previous[next] = current
    return previous #, accumulated_cost[end]

def reconstruct_path(previous, start, end):
    if end in previous:
        path = []
        current = end
        while current != start:
            path.append(current)
            current = previous[current]
        path.append(start)
        path.reverse()
        return path
    return None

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
        time.sleep(sleep_time)

def main():
    bytes_list = read_aoc('aoc18.text')
    bytes = []
    bytes_limit = 1024
    max_x, max_y = 0, 0
    for byte in bytes_list:
        x, y = byte.strip().split(',')
        x, y = int(x), int(y)
        if x > max_x: max_x = x
        if y > max_y: max_y = y
        bytes.append((x, y))
    print(max_x, max_y, *bytes)
    memory_space = []
    for y in range(max_y+1):
        memory_row = []
        for x in range(max_x+1):
            if (x, y) in bytes[:bytes_limit]:
                memory_row.append('#')
                print('#', end='')
            else:
                memory_row.append('.')
                print('.', end='')
        memory_space.append(memory_row)
        print()
    start = (0, 0)
    end = (max_x, max_y)
    reverse = a_star_search(memory_space, start, end)
    route = reconstruct_path(reverse, start, end)
    for byte in bytes[bytes_limit:]:
        x, y = byte
        memory_space[y][x] = '#'
        reverse = a_star_search(memory_space, start, end)
        route = reconstruct_path(reverse, start, end)
        if not route:
            print(byte)
            break
    exit()
    animate_route_on_map(memory_space, route, 10)
    if route:
        print(len(route))
        for y, row in enumerate(memory_space):
            for x, byte in enumerate(row):
                if (x, y) in bytes[:bytes_limit]:
                    print('#', end='')
                elif (x, y) in route:
                    print('O', end='')
                else:
                    print('.', end='')
            print()


if __name__ == '__main__':
    main()
