from collections import deque
import heapq

def modified_bfs(map, start, end, directions):
    pq = [(0, 0, start, [start])]
    visited = {start: 0}
    while pq:
        turn_count, current_direction, (x, y), path = heapq.heappop(pq)
        if (x, y) == end:
            return path, turn_count
        for i, (dx, dy) in enumerate(directions):
            nx, ny = x + dx, y + dy
            if map[ny][nx] in ('.', 'E'):
                new_turn_count = turn_count + (1 if i != current_direction else 0)
                if (nx, ny) not in visited or new_turn_count < visited[(nx, ny)]:
                    visited[(nx, ny)] = new_turn_count
                    new_path = path + [(nx, ny)]
                    heapq.heappush(pq, (new_turn_count, i, (nx, ny), new_path))
    return [None], 0

def find_same_paths(map, start, end, directions, turns, moves):
    q = deque([(start, 0, [start])])
    visited = set()
    paths = []
    while q:
        (x, y), current_direction, path = q.popleft()
        if (x, y) == end: # and len(path) - 1 == moves and count_turns(path) == turns:
            print("found path")
            paths.append((path, count_turns(path)))
            continue
        if len(path)-1 > moves or count_turns(path) > turns:
            print("early terminated")
            continue
        for i, (dx, dy) in enumerate(directions):
            nx, ny = x + dx, y + dy
            if map[ny][nx] in ('.', 'E'):
                if (nx, ny) not in [(px, py) for px, py in path] and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    new_path = path + [(nx, ny)]
                    q.append(((nx, ny), i, new_path))
    return paths

def count_turns(path):
    turns = 0
    for i in range(1, len(path)):
        if i == 1:
            continue
        if len(path[i]) > 2 and len(path[i-1]) > 2 and path[i][2]  != path[i-1][2]:
            turns += 1
    return turns

def main():
    MV_FACTOR = 1
    TR_FACTOR = 1000
    maze_map = []
    with open('aoc16.text') as aoc_file:
        maze_map = [list(line.rstrip()) for line in aoc_file]
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    S, E = (-1, -1), (-1, -1)
    for y, row in enumerate(maze_map):
        for x, cell in enumerate(row):
            if cell == 'S':
                S = (x, y)
            elif cell == 'E':
                E = (x, y)
    path, turns = modified_bfs(maze_map, S, E, directions)
    print(f"Route: Moves: {len(path)-1}, Turns: {turns}, Total Cost: {(turns*TR_FACTOR)+((len(path)-1)*MV_FACTOR)}")
    # print(path)
    paths = find_same_paths(maze_map, S, E, directions, turns, len(path))
    path, turns = paths[0]
    print(f"Also {len(paths)} more routes with same cost ({len(path), turns})")

if __name__ == '__main__':
    main()
