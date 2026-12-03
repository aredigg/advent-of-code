def find_routes(map, start, end, directions):
    stack = [(start, [start])]
    routes = []
    visited = set()
    while stack:
        current_position, path = stack.pop()
        x, y, _ = current_position
        if (x, y) == end:
            routes.append(path[:])
            continue
        for i, (dx, dy) in enumerate(directions):
            nx, ny = x + dx, y + dy
            if map[ny][nx] in ('.', 'E'):
                if (nx, ny) not in [(px, py) for (px, py, _) in path] and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    new_position = (nx, ny, i)
                    new_path = path + [new_position]
                    stack.append((new_position, new_path))
    return routes

def count_moves_and_turns(route):
    moves = len(route) - 1
    turns = 0
    for i in range(1, len(route)):
        if route[i][2] != route[i - 1][2]:
            turns += 1
    return moves, turns

def calculate_costs(routes, move_cost_factor, turn_cost_factor):
    costs = []
    for route in routes:
        moves, turns = count_moves_and_turns(route)
        cost = moves * move_cost_factor + turns * turn_cost_factor
        costs.append((route, moves, turns, cost))
    return costs

def main():
    MV_FACTOR = 1
    TR_FACTOR = 1000
    maze_map = []
    with open('aoc16.text') as aoc_file:
        maze_map = [list(line.rstrip()) for line in aoc_file]
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    S, E = (-1, -1, 0), (-1, -1)
    for y, row in enumerate(maze_map):
        for x, cell in enumerate(row):
            if cell == 'S':
                S = (x, y, 0)
            elif cell == 'E':
                E = (x, y)
    routes = find_routes(maze_map, S, E, directions)
    costs = sorted(calculate_costs(routes, MV_FACTOR, TR_FACTOR), key=lambda x: x[3])
    for route, moves, turns, total_cost in costs:
        print(f"Route: Moves: {moves}, Turns: {turns}, Total Cost: {total_cost}")

if __name__ == '__main__':
    main()
