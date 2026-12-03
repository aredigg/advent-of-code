import time

with open('aoc11.text', 'r') as aoc_file:
    for line in aoc_file:
        start_time = time.time()
        stones = line.strip().split()
        for i in range(25):
            print(f"{i+1:2} {time.time()-start_time:5.1f} s |", end='')
            if (i+1)%5 == 0: print()
            next_stones = []
            for stone in stones:
                #print(f"  Stone {stone} {int(stone)} {len(stone)%2} {int(stone[(len(stone)//2):])} {int(stone[:-(len(stone)//2)])}", end='')
                try:
                    # Rule 1
                    if int(stone) == 0:
                        next_stones.append(str(1))
                    # Rule 2
                    elif len(stone)%2 == 0:
                        next_stones.append(str(int(stone[:-(len(stone)//2)])))
                        next_stones.append(str(int(stone[(len(stone)//2):])))
                    # Rule 3
                    else:
                        next_stones.append(str(int(stone)*2024))
                except ValueError:
                    print('V', stone, end='')
                    pass
            #print()
            #print(*next_stones)
            stones = next_stones
        print(f"\n Stones: {len(stones)}")
