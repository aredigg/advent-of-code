from collections import defaultdict, deque

with open("puzzle_input") as instructions_file:
    # create a graph
    graph = defaultdict(set)
    for instruction in instructions_file:
        light, connections = instruction.strip().split("-")
        light = int(light)
        for connection in map(int, connections.split(",")):
            graph[light].add(connection)
            graph[connection].add(light)
    # find the middle of the graph
    # we are a square so should be easy
    # corners have only two edges
    corners = [light for light in graph if len(graph[light]) == 2]
    # BFS, what is furthest from the corners?
    queue = deque(corners)
    visited = set(corners)
    light = None
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    print(light)
