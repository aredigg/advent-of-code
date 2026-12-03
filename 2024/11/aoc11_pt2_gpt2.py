from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import Manager
import time
import os

BLINKS = 25

def blinker(stones):
    next_stones = []
    for stone in stones:
        if stone == 0:
            next_stones.append(1)
        elif stone > 9 and (len(str(stone)) & 1 == 0):
            stoned = str(stone)
            mid = len(stoned) >> 1
            next_stones.extend([int(stoned[:mid]), int(stoned[mid:])])
        else:
            next_stones.append(stone * 2024)
    return next_stones

def blinker_piles(pile, lead, lock):
    print_process = False
    if lead[0] == -1:
        with lock:
            if lead[0] == -1:
                lead[0] = os.getpid()
                print_process = True

    start = time.perf_counter()
    previous = start
    for i in range(BLINKS):
        if print_process:
            lap_time = time.perf_counter() - start
            print(f"{i+1:2} {lap_time:7.2f} s, next est {lap_time+previous:7.2f} s, lead stones {len(pile):12}")
            previous = lap_time

        stones_in_pile = len(pile)
        for index in range(stones_in_pile):
            if pile[index] == 0:
                pile[index] = 1
            elif pile[index] > 9 and len(str(pile[index])) & 1 == 0:
                stone = str(pile[index])
                mid = len(stone) >> 1
                pile[index] = int(stone[:mid])
                pile.append(int(stone[mid:]))
            else:
                pile[index] *= 2024
    return pile

def process_file(filename):
    with open(filename, 'r') as f:
        for line in f:
            piles = [[int(n)] for n in line.strip().split()]
            n_cores = len(piles)
            stones = []

            with Manager() as manager:
                lead = manager.list([-1])  # Shared memory for leader PID
                lock = manager.Lock()      # Lock for exclusive access

                with ProcessPoolExecutor(max_workers=n_cores) as executor:
                    futures = {executor.submit(blinker_piles, pile, lead, lock): pile for pile in piles}
                    for future in as_completed(futures):
                        stones.extend(future.result())

            print(f"\nStones: {len(stones)}")

if __name__ == "__main__":
    process_file('aoc11.text')
