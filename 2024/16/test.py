import heapq
from collections import defaultdict

def heuristic(a, b):
    # Use Manhattan distance as the heuristic function
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def modified_a_star_search(maze, start, goal):
    # Allowed movement directions: right, down, left, up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    turn_cost = 1000

    # Priority queue and start conditions
    priority_queue = []
    heapq.heappush(priority_queue, (0, start, -1))  # (priority, current_node, direction)

    came_from = defaultdict(list)
    cost_so_far = {start: 0}  # Keeps track of the cost from start to each node

    while priority_queue:
        current_priority, current, current_dir = heapq.heappop(priority_queue)

        if current == goal:
            continue  # Continue processing to find all possible paths with the same cost

        # Explore neighbors
        for dir_index, direction in enumerate(directions):
            neighbor = (current[0] + direction[0], current[1] + direction[1])

            # Skip illegal movements (out of bounds or walls)
            if not (0 <= neighbor[0] < len(maze) and 0 <= neighbor[1] < len(maze[0])):
                continue
            if maze[neighbor[0]][neighbor[1]] == 1:
                continue

            # Calculate new cost including turn cost if direction changed
            new_cost = cost_so_far[current] + 1  # Each movement costs 1
            if current_dir != -1 and current_dir != dir_index:
                new_cost += turn_cost

            if neighbor not in cost_so_far or new_cost <= cost_so_far[neighbor]:
                if new_cost < cost_so_far.get(neighbor, float('inf')):
                    cost_so_far[neighbor] = new_cost
                    came_from[neighbor] = [current]
                elif new_cost == cost_so_far[neighbor]:
                    came_from[neighbor].append(current)

                priority = new_cost + heuristic(goal, neighbor)
                heapq.heappush(priority_queue, (priority, neighbor, dir_index))

    # Collect all paths from start to goal
    all_paths = collect_paths(came_from, start, goal)
    return all_paths

def collect_paths(came_from, start, goal):
    paths = []
    if goal not in came_from:
        return paths

    def dfs(current, path):
        if current == start:
            paths.append(path.copy())
            return
        for predecessor in came_from[current]:
            path.append(current)
            dfs(predecessor, path)
            path.pop()

    dfs(goal, [])
    return [path[::-1] for path in paths]

# Example Usage
maze = [
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0]
]
start = (0, 0)
goal = (4, 4)

all_paths = modified_a_star_search(maze, start, goal)
print("All Paths with Same Cost:")
for path in all_paths:
    print(path)
