def dfs(map, position, visited, path, routes, directions, E):
    x, y = position
    if position == E:
        routes.append(path[:])
        return
    visited[y][x] = True
    for i, (dx, dy) in enumerate(directions):
        nx, ny = x + dx, y + dy
        if not visited[ny][nx] and map[ny][nx] in ('.', 'E'):
            path.append((nx, ny, i))
            dfs(map, (nx, ny), visited, path, routes, directions, E)
            path.pop()
    visited[y][x] = False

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
    MOVE_COST = 1
    TURN_COST = 1000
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
    routes = []
    visited = [[False for _ in range(len(maze_map[0]))] for _ in range(len(maze_map))]
    path = [(S[0], S[1], 0)]
    dfs(maze_map, S, visited, path, routes, directions, E)

    costs = sorted(calculate_costs(routes, MOVE_COST, TURN_COST), key=lambda x: x[3])
    for route, moves, turns, total_cost in costs:
        print(f"Route: Moves: {moves}, Turns: {turns}, Total Cost: {total_cost}")


if __name__ == '__main__':
    main()
