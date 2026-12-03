
with open('aoc01.text', 'r') as aoc_file:
    left_list = []
    right_list = []
    similarity = 0
    for line in aoc_file:
        left, right = line.strip().split()
        left_list.append(left)
        right_list.append(right)
    if len(left_list) == len(right_list):
        for n in range(len(left_list)):
            count = 0
            for m in range(len(right_list)):
                if (left_list[n] == right_list[m]):
                    count += 1
            similarity += int(left_list[n]) * count
        print(similarity)
