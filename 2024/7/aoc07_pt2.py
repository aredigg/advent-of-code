def generate(length):
    if length == 0:
        return [[]]
    recurse = generate(length-1)
    op_array = []
    for array in recurse:
        op_array.append(array+['+'])
        op_array.append(array+['*'])
        op_array.append(array+['|'])
    return op_array


with open('aoc07.text', 'r') as aoc_file:
    calibration_result = 0
    for line in aoc_file:
        expression = line.strip().split()
        result = int(expression[0][:-1])
        values = [int(v) for v in expression[1:]]
        # try each configuration, we have either + or *
        configurations = generate(len(values)-1)
        for operators in configurations:
            test_value = values[0]
            # print(test_value, end='')
            for value, operator in zip(values[1:], operators):
                if operator == '+':
                    # print(' +', value, end='')
                    test_value += value
                if operator == '*':
                    # print(' *', value, end='')
                    test_value *= value
                if operator == '|':
                    # print(' |', value, end='')
                    test_value = int(str(test_value)+str(value))
            # print(' =', test_value, result)
            if test_value == result:
                calibration_result += result
                break
    print(calibration_result)
