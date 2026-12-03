SEARCH_WORD = "XMAS"
SEARCH_WORD_R = SEARCH_WORD[::-1]
with open('aoc04.text', 'r') as aoc_file:
    word_len = len(SEARCH_WORD)
    elf_grid = [line.rstrip() for line in aoc_file]
    counter = 0
    # horizontal
    for line in elf_grid:
        for i in range(word_len, len(line)+1):
            if line[i-word_len:i] == SEARCH_WORD:
                counter += 1
            if line[i-word_len:i] == SEARCH_WORD_R:
                counter += 1
    # vertical
    tr_elf_grid = []
    for x in range(len(elf_grid[0])):
        tr_line = []
        for y in range(len(elf_grid)):
            tr_line.append(elf_grid[y][x])
        tr_elf_grid.append(''.join(tr_line))
    for line in tr_elf_grid:
        for i in range(word_len, len(line)+1):
            if line[i-word_len:i] == SEARCH_WORD:
                counter += 1
            if line[i-word_len:i]  == SEARCH_WORD_R:
                counter += 1
    #diagonal
    rot_elf_grid = []
    rws = len(elf_grid)
    cls = len(elf_grid)
    max = rws+cls # could have pythagorased a better max
    work_elf_grid = [['' for _ in range(max)] for _ in range(max)]
    for x in range(rws):
        for y in range(cls):
            work_elf_grid[x+y][cls-1+y-x] = elf_grid[x][y]
    for line in work_elf_grid:
        rot_elf_grid.append(''.join(line))
    for line in rot_elf_grid:
        for i in range(word_len, len(line)+1):
            if line[i-word_len:i] == SEARCH_WORD:
                counter += 1
            if line[i-word_len:i] == SEARCH_WORD_R:
                counter += 1
    # reverse diagonal
    rrot_elf_grid = []
    work_elf_grid = [['' for _ in range(max)] for _ in range(max)]
    for x in range(rws):
        for y in range(cls):
            work_elf_grid[cls-1+y-x][x+y] = elf_grid[x][y]
    for line in work_elf_grid:
        rrot_elf_grid.append(''.join(line))
    for line in rrot_elf_grid:
        for i in range(word_len, len(line)+1):
            if line[i-word_len:i] == SEARCH_WORD:
                counter += 1
            if line[i-word_len:i] == SEARCH_WORD_R:
                counter += 1
    print("Total: ",counter)
