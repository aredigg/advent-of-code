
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
    disk_map_len = len(disk_map)
    for block_id, block in enumerate(disk_map):
        if block == '.':
            while (move_block := disk_map.pop()) == '.':
                pass
            disk_map[block_id] = move_block
#    for block_id in range(len(disk_map)):
#        if block_id < len(disk_map) and disk_map[block_id] == '.':
#            move_block = disk_map.pop()
#            while move_block == '.':
#                move_block = disk_map.pop()
#            else:
#                disk_map[block_id] = move_block
    # print(*disk_map)
    checksum = 0
    for block_index, block in enumerate(disk_map):
        checksum += block_index*int(block)
    print(checksum)
