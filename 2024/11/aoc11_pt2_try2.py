from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import Manager
import time
import os

BLINKS = 35

HARDV = 2024
VALUE_TABLE1 = {0:1}
VALUE_TABLE2 = {}

for n in range(1,10):
    VALUE_TABLE1 |= {n:n*HARDV}

for n in range(1,5):
    nstr = str(n*HARDV)
    nstr1 = int(nstr[:2])
    nstr2 = int(nstr[2:])
    VALUE_TABLE2 |= {n*HARDV:(nstr1,nstr2)}
    VALUE_TABLE2 |= {nstr1:(int(str(nstr1)[:1]),int(str(nstr1)[1:]))}
    VALUE_TABLE2 |= {nstr2:(int(str(nstr2)[:1]),int(str(nstr2)[1:]))}


for n in range(5,10):
    VALUE_TABLE1 |= {n*HARDV:n*HARDV*HARDV}
    nstr = str(n*HARDV*HARDV)
    if len(nstr) == 8:
        nstr1 = int(nstr[:4])
        nstr2 = int(nstr[4:])
        VALUE_TABLE2 |= {int(nstr):(nstr1,nstr2)}
        nstr1_0 = str(nstr1)
        if len(nstr1_0) == 4:
            nstr1_1 = int(nstr1_0[:2])
            nstr1_2 = int(nstr1_0[2:])
            VALUE_TABLE2 |= {int(nstr1_0):(nstr1_1,nstr1_2)}
            if len(str(nstr1_1)) == 2:
                VALUE_TABLE2 |= {nstr1_1:(int(str(nstr1_1)[:1]),int(str(nstr1_1)[1:]))}
            if len(str(nstr1_2)) == 2:
                VALUE_TABLE2 |= {nstr1_2:(int(str(nstr1_2)[:1]),int(str(nstr1_2)[1:]))}
        nstr2_0 = str(nstr2)
        if len(nstr2_0) == 4:
            nstr2_1 = int(nstr2_0[:2])
            nstr2_2 = int(nstr2_0[2:])
            VALUE_TABLE2 |= {int(nstr2_0):(nstr2_1,nstr2_2)}
            if len(str(nstr2_1)) == 2:
                VALUE_TABLE2 |= {nstr2_1:(int(str(nstr2_1)[:1]),int(str(nstr2_1)[1:]))}
            if len(str(nstr2_2)) == 2:
                VALUE_TABLE2 |= {nstr2_2:(int(str(nstr2_2)[:1]),int(str(nstr2_2)[1:]))}

# print(VALUE_TABLE1)
# print(VALUE_TABLE2)

def blinker_piles(pile, lead, lock):
    print_process = False
    if lead[0] == -1:
        with lock:
            if lead[0] == -1:
                lead[0] = os.getpid()
                print_process = True

    start = time.perf_counter()
    previous = start
    values = {}
    for i in range(BLINKS):
        if print_process:
            lap_time = time.perf_counter() - start
            print(f"{i+1:2} {lap_time:7.2f} s, next est {lap_time+previous:7.2f} s, {lap_time+lap_time+previous:7.2f} s. lead stones {len(pile):12}")
            previous = lap_time

        stones_in_pile = len(pile)
        for index in range(stones_in_pile):
            if pile[index] in values:
                values[pile[index]] += 1
            else:
                values[pile[index]] = 1
            if pile[index] in VALUE_TABLE1:
                pile[index] = VALUE_TABLE1[pile[index]]
            elif pile[index] in VALUE_TABLE2:
                p1, p2 = VALUE_TABLE2[pile[index]]
                pile[index] = p1
                pile.append(p2)
            elif (pile[index] > 9 or (10000 > pile[index] >= 100000)) and len(str(pile[index])) & 1 == 0:
                stone = str(pile[index])
                mid = len(stone) >> 1
                pile[index] = int(stone[:mid])
                pile.append(int(stone[mid:]))
            else:
                pile[index] *= 2024
    sorted_values = dict(sorted(values.items(), key=lambda item: item[1], reverse=True))
    for k, v in sorted_values.items():
        if v > 1_000:
            if (k in VALUE_TABLE1) or (k in VALUE_TABLE2):
                pass
            else:
                print(f"{k:12}: {v:5}")
    return pile

def process_file(filename):
    with open(filename, 'r') as f, open(f"{filename}-{BLINKS}.out", 'w') as out_file:
        n_cores = 1
        cores = os.cpu_count()
        if cores:
            n_cores = int(cores)

        for line in f:
            counter = 0
            all_stones = list(map(int, line.strip().split()))
            #piles = [[int(n)] for n in line.strip().split()]
            #n_cores = len(piles)
            #n_cores = 1
            #piles = [[int(n) for n in line.strip().split()]]
            #stones = list(map(int, line.strip().split()))
            #k, m = divmod(len(stones), n_cores)
            #piles = [stones[i * k + min(i, m):(i + 1) * k + min(i + 1, m)] for i in range(n_cores)]
            for i in range(0, len(all_stones), n_cores):
                print("\033[2J\033[H")
                print(f"Stones {i}-{i+n_cores} of {len(all_stones)}. Now {counter}")
                piles = [all_stones[i:i+n_cores]]
                stones = []

                with Manager() as manager:
                    lead = manager.list([-1])  # Shared memory for leader PID
                    lock = manager.Lock()      # Lock for exclusive access

                    with ProcessPoolExecutor(max_workers=n_cores) as executor:
                        futures = {executor.submit(blinker_piles, pile, lead, lock): pile for pile in piles}
                        for future in as_completed(futures):
                            stones.extend(future.result())

                # print(f"\nStones: {len(stones)}")
                counter += len(stones)
                out_file.write(' '.join(map(str, stones)))
                out_file.write(' ')
            print(f"\nStones: {counter}")

if __name__ == "__main__":
    process_file('aoc11.text-30.out')
