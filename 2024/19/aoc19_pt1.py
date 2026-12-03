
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

def main():
    towel_list = read_aoc('aoc19.text')
    towel_patterns = towel_list[0].strip().split(', ')
    towel_designs = towel_list[2:]
    counter = 0
    for design in towel_designs:
        print(f"\n ---- {design} ----")
        test_patterns = []
        for pattern in towel_patterns:
            if pattern in design:
                test_patterns.append(pattern)
        print(*test_patterns)
        if is_possible(0, design, test_patterns):
            counter += 1

    print(counter)

if __name__ == '__main__':
    main()
