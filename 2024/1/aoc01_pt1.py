
with open('aoc01.text', 'r') as aoc_file:
    left_list = []
    right_list = []
    distance = 0
    for line in aoc_file:
        left, right = line.strip().split()
        left_list.append(left)
        right_list.append(right)
    if len(left_list) == len(right_list):
        left_list.sort()
        right_list.sort()
        for n in range(len(left_list)):
            distance += abs(int(left_list[n])-int(right_list[n]))
        print(distance)
