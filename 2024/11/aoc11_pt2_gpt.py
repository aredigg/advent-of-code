from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import Value
import time, os

BLINKS = 25

def blinker(stones):
    next_stones = []
    for stone in stones:
        num = int(stone)
        if num == 0:
            next_stones.append('1')
        elif len(stone) & 1 == 0:
            mid = len(stone) >> 1
            next_stones.extend([str(int(stone[:mid])), str(int(stone[mid:]))])
        else:
            next_stones.append(str(num*2024))
    return next_stones

def blinker_piles(pile, lead):
    start_time = time.time()
    with lead.get_lock():
        if not lead.value:
            lead.value = True
            print(f"Leader {os.getpid():10}")
    for i in range(BLINKS):
        if (i + 1) & 3 == 0:
            print(f"{os.getpid():10} {i+1:2} {time.time() - start_time:5.1f} s")
        pile = blinker(pile)
    return pile

def process_file(filename):
    with open(filename, 'r') as aoc_file:
        for line in aoc_file:
            start_time = time.time()
            piles = [[n] for n in line.strip().split()]
            cores = len(piles)
            stones = []
            lead = Value('b', False)
            with ProcessPoolExecutor(max_workers=cores) as exec:
                futures = {exec.submit(blinker_piles, pile, lead): pile for pile in piles}
                for future in as_completed(futures):
                    stones.extend(future.result())
            print(f"\n Stones: {len(stones)}")

if __name__ == "__main__":
    process_file('aoc11.text')
