from collections import defaultdict, deque
from math import isqrt

# specifics = {
#     1: (11, 20),
#     2: (10, 22),
#     3: (12, 20),
# }

specifics = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def bfs(graph, start):
    queue = deque([start])
    distances = {start: 0}

    while queue:
        light = queue.popleft()

        for neighbor in graph[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances


def orient_grid():
    for left in corners:
        for right in corners:
            # Corners must belong to the same side.
            if distances[left][right] != size - 1:
                continue

            coordinates = {}

            for light in graph:
                d1 = distances[left][light]
                d2 = distances[right][light]

                x = (d1 - d2 + size - 1) // 2
                y = d1 - x

                coordinates[light] = (x, y)

            # Calculate the translation using light 1.
            dx = specifics[1][0] - coordinates[1][0]
            dy = specifics[1][1] - coordinates[1][1]

            # Translate the entire grid.
            coordinates = {
                light: (x + dx, y + dy) for light, (x, y) in coordinates.items()
            }

            # Verify the orientation against all known coordinates.
            if all(
                coordinates[light] == position for light, position in specifics.items()
            ):
                return coordinates


with open("puzzle_input") as instructions_file:
    # create a graph
    graph = defaultdict(set)
    for instruction in instructions_file:
        light, connections = instruction.strip().split("-")
        light = int(light)
        for connection in map(int, connections.split(",")):
            graph[light].add(connection)
            graph[connection].add(light)

    size = isqrt(len(graph))
    corners = [light for light in graph if len(graph[light]) == 2]
    distances = {corner: bfs(graph, corner) for corner in corners}

    coordinates = orient_grid()
    if coordinates is not None:
        print(coordinates[2026])
