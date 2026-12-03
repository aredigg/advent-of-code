import copy

def print_map(map):
    for row in map:
        for c in row:
            print(f"{c:>2}", end='')
        print()

def count_map(map):
    counter = 0
    rating = 0
    for row in map:
        for c in row:
            if int(c) > 9:
                counter += 1
                rating += int(c)-9
    return counter, rating

def find_trail(x, y, map):
    # print(f"Trailhead {x} {y}")
    trail_map = copy.deepcopy(map)
    traverse_map(x, y, trail_map, 0)
    # print_map(trail_map)
    # print(f" -- Score: {count_map(trail_map):2} --")
    return count_map(trail_map)

def check_map(x, y, map, step):
    if 0 <= y < len(map) and 0 <= x < len(map[0]):
        nstep = int(map[y][x])
        if nstep >= 9 and step == 8:
            map[y][x] = str(int(map[y][x]) + 1)
            return
        elif nstep == step+1:
            traverse_map(x, y, map, step+1)

def traverse_map(x, y, map, step):
    #north
    check_map(x, y-1, map, step)
    #south
    check_map(x, y+1, map, step)
    #east
    check_map(x+1, y, map, step)
    #west
    check_map(x-1, y, map, step)

with open('aoc10.text', 'r') as aoc_file:
    trailhead_score = 0
    trailhead_rating = 0
    topo_map = [list(line.rstrip()) for line in aoc_file]
    for y in range(len(topo_map)):
        for x in range(len(topo_map[0])):
            if topo_map[y][x] == '0':
                score, rating = find_trail(x, y, topo_map)
                trailhead_score += score
                trailhead_rating += rating
    print(f"Total score: {trailhead_score}, rating: {trailhead_rating}")
