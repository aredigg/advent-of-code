
def read_aoc(filename):
    with open(filename, 'r') as aoc_file:
        input = aoc_file.read().splitlines()
        return input

def overwrite(original_string, substring, start_index):
    end_index = start_index + len(substring)
    if end_index <= len(original_string):
        return original_string[:start_index] + substring + original_string[end_index:]
    return original_string

def is_possible(index, design, patterns):
    if index == len(design):
        return True
    for pattern in patterns:
        next = index + len(pattern)
        if next <= len(design) and design[index:next] == pattern:
            if is_possible(next, design, patterns):
                return True
    return False

def find_ways(index, design, patterns, memo):
    if index == len(design):
        return 1
    if index in memo:
        return memo[index]
    count = 0
    for pattern in patterns:
        next_index = index + len(pattern)
        if next_index <= len(design) and design[index:next_index] == pattern:
            count += find_ways(next_index, design, patterns, memo)
    memo[index] = count
    return count

def main():
    towel_list = read_aoc('aoc19.text')
    towel_patterns = towel_list[0].strip().split(', ')
    towel_designs = towel_list[2:]
    counter = 0
    for design in towel_designs:
        test_patterns = []
        for pattern in towel_patterns:
            if pattern in design:
                test_patterns.append(pattern)
        memo = {}
        counter += find_ways(0, design, test_patterns, memo)

    print(counter)

if __name__ == '__main__':
    main()
