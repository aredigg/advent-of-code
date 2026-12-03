
with open('aoc04.text', 'r') as aoc_file:
    elf_grid = [line.rstrip() for line in aoc_file]
    counter = 0
    for y in range(len(elf_grid)):
        x = 0
        for x in range(len(elf_grid[0])):
            if elf_grid[y][x] == 'A':
                try:
                    if elf_grid[y-1][x-1] == 'M' and elf_grid[y+1][x+1] == 'S':
                        if elf_grid[y+1][x-1] == 'M' and elf_grid[y-1][x+1] == 'S':
                            counter += 1
                        elif elf_grid[y+1][x-1] == 'S' and elf_grid[y-1][x+1] == 'M':
                            counter += 1
                    elif elf_grid[y-1][x-1] == 'S' and elf_grid[y+1][x+1] == 'M':
                        if elf_grid[y+1][x-1] == 'M' and elf_grid[y-1][x+1] == 'S':
                            counter += 1
                        elif elf_grid[y+1][x-1] == 'S' and elf_grid[y-1][x+1] == 'M':
                            counter += 1
                except IndexError:
                    pass
    print(counter)
