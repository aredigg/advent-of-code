
with open('aoc09.text', 'r') as aoc_file:
    compact_disk_map = [list(line.rstrip()) for line in aoc_file][0]
    # print(compact_disk_map)
    disk_map = []
    free_space_blocks = False
    file_id = 0
    for c in compact_disk_map:
        if free_space_blocks:
            for i in range(int(c)):
                disk_map.append('.')
            free_space_blocks = False
        else:
            for i in range(int(c)):
                disk_map.append(file_id)
            file_id += 1
            free_space_blocks = True
    # print(*disk_map)
    free_blocks_map = {}
    free_blocks = 0
    file_id = 0
    file_blocks_map = {}
    file_blocks = 0
    for block_id, block in enumerate(disk_map):
        if block == '.':
            free_blocks += 1
            if file_blocks > 0:
                file_blocks_map[block_id-file_blocks] = (file_id, file_blocks)
                file_id += 1
            file_blocks = 0
        elif block != int(file_id):
            if file_blocks > 0:
                file_blocks_map[block_id-file_blocks] = (file_id, file_blocks)
                file_id += 1
            file_blocks = 1
        else:
            file_blocks += 1
            if free_blocks > 0:
                free_blocks_map[block_id-free_blocks] = free_blocks
            free_blocks = 0
    if file_blocks > 0:
        file_blocks_map[len(disk_map)-file_blocks] = (file_id, file_blocks)

    # print(free_blocks_map)
    # print(file_blocks_map)

    for block_id in range(len(disk_map),0,-1):
        if block_id in file_blocks_map:
            for free_block_id in range(len(disk_map)):
                if free_block_id in free_blocks_map and free_blocks_map[free_block_id] >= file_blocks_map[block_id][1]:
                    if block_id > free_block_id:
                        if free_blocks_map[free_block_id] > file_blocks_map[block_id][1]:
                            new_size = free_blocks_map[free_block_id] - file_blocks_map[block_id][1]
                            free_blocks_map[free_block_id+file_blocks_map[block_id][1]] = new_size
                        del free_blocks_map[free_block_id]
                        file_blocks_map[free_block_id] = file_blocks_map[block_id]
                        del file_blocks_map[block_id]
                        break

    # print(free_blocks_map)
    # print(file_blocks_map)

    checksum = 0
    for block_id in range(len(disk_map)):
        if block_id in file_blocks_map:
            for i in range(file_blocks_map[block_id][1]):
                checksum += (block_id+i) * file_blocks_map[block_id][0]
    print(checksum)
