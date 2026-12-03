def is_in_bounds(x, y, grid):
    return 0 <= x < len(grid[0]) and 0 <= y < len(grid)

try:
    with open('aoc04.text', 'r') as aoc_file:
        elf_grid = [line.rstrip() for line in aoc_file]
except FileNotFoundError:
    print("File not found. Please check the filename and try again.")
    exit(1)

counter = 0
for y in range(len(elf_grid)):
    for x in range(len(elf_grid[0])):
        if elf_grid[y][x] == 'A':
            # Check diagonal bounds
            if is_in_bounds(x-1, y-1, elf_grid) and is_in_bounds(x+1, y+1, elf_grid) and is_in_bounds(x-1, y+1, elf_grid) and is_in_bounds(x+1, y-1, elf_grid):
                if ((elf_grid[y-1][x-1], elf_grid[y+1][x+1]) in [('M', 'S'), ('S', 'M')]) and \
                   ((elf_grid[y-1][x+1], elf_grid[y+1][x-1]) in [('M', 'S'), ('S', 'M')]):
                    counter += 1

print(counter)
