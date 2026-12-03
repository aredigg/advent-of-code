pattern = "roygbv"
positions = {color: n for n, color in enumerate(pattern)}
with open("puzzle_input") as program:
    ip = 0
    ip_len = len(pattern)
    instructions = program.readline().strip()
    for instruction in instructions:
        # print(instruction, positions[instruction])
        lip = ip % ip_len
        cip = positions[instruction]
        ip -= lip
        if cip <= lip:
            ip += ip_len
        ip += cip
        # print("=", ip)
    print(ip)
