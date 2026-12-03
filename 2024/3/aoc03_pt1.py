
with open('aoc03.text', 'r') as aoc_file:
    NUMBER_SET = "0123456789"
    mul_results = 0
    for line in aoc_file:
        uncorrupted = False
        number_mode = 0
        instruction = []
        factor_1 = ""
        factor_2 = ""
        for c in line:
            if number_mode == 1:
                if c == ',':
                    number_mode = 2
                elif c in NUMBER_SET:
                    factor_1 += c
                else:
                    instruction = []
                    uncorrupted = False
                    number_mode = 0
                    factor_1 = ""
                    factor_2 = ""
                    continue
            elif number_mode == 2:
                if c == ')':
                    number_mode = 3
                elif c in NUMBER_SET:
                    factor_2 += c
                else:
                    instruction = []
                    uncorrupted = False
                    number_mode = 0
                    factor_1 = ""
                    factor_2 = ""
                    continue
            else:
                if (c == 'm') or (c == 'u' and len(instruction)==1 and instruction[0] == 'm') or (c == 'l' and len(instruction)==2 and instruction[0] == 'm' and instruction[1] == 'u'):
                    instruction.append(c)
                    uncorrupted = True
                    continue
                elif uncorrupted and len(instruction)==3 and c == '(':
                    number_mode = 1
                else:
                    instruction = []
                    uncorrupted = False
                    continue
            if number_mode == 3 and uncorrupted:
                print(f"{instruction}({int(factor_1)},{int(factor_2)})")
                mul_results += int(factor_1) * int(factor_2)
                uncorrupted = False
                number_mode = 0
                instruction = []
                factor_1 = ""
                factor_2 = ""
    print(mul_results)
