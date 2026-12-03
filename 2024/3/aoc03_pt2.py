
with open('aoc03.text', 'r') as aoc_file:
    NUMBER_SET = "0123456789"
    mul_results = 0
    do_enabled = True
    for line in aoc_file:
        uncorrupted = False
        number_mode = 0
        instruction_mul = "mul("
        instruction_do = "do()"
        instruction_dont = "don't()"
        factor_1 = -1
        factor_2 = -1
        for i in range(len(line)):
            if uncorrupted and number_mode > 0:
                if line[i] == ',':
                    factor_1 = int(line[number_mode:i])
                    number_mode = i+1
                elif line[i] == ')' and factor_1 >= 0:
                    factor_2 = int(line[number_mode:i])
                elif line[i] not in NUMBER_SET:
                    uncorrupted = False
            if line[i-len(instruction_mul):i] == instruction_mul:
                number_mode = i
                uncorrupted = True
                factor_1 = -1
                factor_2 = -1
            if line[i-len(instruction_do):i] == instruction_do:
                do_enabled = True
                number_mode = 0
                uncorrupted = False
            if line[i-len(instruction_dont):i] == instruction_dont:
                do_enabled = False
                number_mode = 0
                uncorrupted = False
            if uncorrupted and factor_1 >= 0 and factor_2 >= 0:
                if do_enabled:
                    mul_results += factor_1 * factor_2
                uncorrupted = False
                factor_1 = -1
                factor_2 = -1
    print(mul_results)
