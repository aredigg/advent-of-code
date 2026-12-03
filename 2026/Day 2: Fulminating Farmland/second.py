pattern = "roygbv"
with open("puzzle_input") as program:
    instructions = program.readline().strip()
    positions = {
        color: (len(pattern) if n == 0 else n) for n, color in enumerate(pattern)
    }
    order = sorted(pattern, key=positions.__getitem__, reverse=True)
    instructions = "".join(item * instructions.count(item) for item in order)

    positions = {color: n for n, color in enumerate(pattern)}
    ip = 0
    ip_len = len(pattern)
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
