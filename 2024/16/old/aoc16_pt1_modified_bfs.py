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
    path, turn_count = modified_bfs(maze_map, S, E, directions)
    print(f"Route: Moves: {len(path)-1}, Turns: {turn_count}, Total Cost: {turn_count*TR_FACTOR+len(path)-1*MV_FACTOR}")

if __name__ == '__main__':
    main()
