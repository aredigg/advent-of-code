import heapq
import time

def manhattan_distance(a, b):
    ax, ay = a
    bx, by = b
    return abs(ax - bx) + abs(ay - by)

def a_star_search(map, start, end):
    dirs = [(1,0), (0,1), (-1,0), (0, -1)]
    turn_cost = 1000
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
            # Bounds are protected by walls, so only check for walls
            if map[ny][nx] == '#':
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
    return previous, accumulated_cost[end]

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
        input = aoc_file.readlines()
        return input

def animate_route_on_map(map, route, frequency):
    sleep_time = 1/frequency
    print('\033[2J\033[H')
    for step, position in enumerate(route):
        print('\033[H', end='')
        px, py = position
        for y, row in enumerate(map):
            for x, plot in enumerate(row):
                if x == px and y == py:
                    print('※', end='')
                elif (x, y) in route:
                    print('‧', end='')
                elif plot == '#':
                    print('█', end='')
                else:
                    print(' ', end='')
            print()
        print(f"Map size {len(map[0])-1}x{len(map)} - position {px+1}x{py+1} - step {step+1}/{len(route)}", ' '*20)
        time.sleep(sleep_time)


def main():
    maze = read_aoc('aoc16-test2.text')
    start, end = (-1,-1), (-1,-1)
    for y, row in enumerate(maze):
        for x, plot in enumerate(row):
            if plot == 'S':
               start = (x, y)
            if plot == 'E':
                end = (x,y)
    reverse, cost = a_star_search(maze, start, end)
    route = reconstruct_path(reverse, start, end)
    animate_route_on_map(maze, route, 10)
    print(f"Advent of Code 2024 part 1: Cost = {cost}")

if __name__ == '__main__':
    main()
