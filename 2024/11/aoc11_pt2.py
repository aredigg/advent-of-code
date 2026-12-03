from concurrent import futures
from concurrent.futures import ProcessPoolExecutor, as_completed
import time

CORES = 8
BLINKS = 75

def blinker(stones):
    next_stones = []
    for stone in stones:
        try:
            if int(stone) == 0:
                next_stones.append(str(1))
            elif len(stone)%2 == 0:
                next_stones.append(str(int(stone[:-(len(stone)//2)])))
                next_stones.append(str(int(stone[(len(stone)//2):])))
            else:
                next_stones.append(str(int(stone)*2024))
        except ValueError:
            print('V', stone, end='')
            pass
    return next_stones

def blinker_piles(pile):
    global BLINKS, CORES
    start_time = time.time()
    next_pile = []
    print(f"\n Pile: {len(pile)}")
    for i in range(30, BLINKS):
        if (i+1)%5 == 0: print(f"{i+1:2} {time.time()-start_time:5.1f} s")
        pile = blinker(pile)
    print(f"\n Pile: {len(pile)}")
    return pile

if __name__ == "__main__":
    with open('aoc11.text', 'r') as aoc_file:
        for line in aoc_file:
            start_time = time.time()
            stones = line.strip().split()
            for i in range(30):
                print(f"{i+1:2} {time.time()-start_time:5.1f} s |", end='')
                if (i+1)%5 == 0: print()
                stones = blinker(stones)
            k, m = divmod(len(stones), CORES)
            piles = [stones[n*k+min(n,m):(n+1)*k+min(n+1,m)] for n in range(CORES)]
            stones = []
            with ProcessPoolExecutor(max_workers=CORES) as exec:
                futures = {exec.submit(blinker_piles, pile): pile for pile in piles}
                for future in as_completed(futures):
                    stones.extend(future.result())

            print(f"\n Stones: {len(stones)}")
