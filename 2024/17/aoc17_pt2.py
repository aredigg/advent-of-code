from re import A
from typing_extensions import Match


class Computer:
    def __init__(self, a, b, c, program) -> None:
        self._register_a = a
        self._register_b = b
        self._register_c = c
        self._program = program
        self._instruction_pointer = 0
        self._output = []
        self._opcodes = {
            0: self._adv,
            1: self._bxl,
            2: self._bst,
            3: self._jnz,
            4: self._bxc,
            5: self._out,
            6: self._bdv,
            7: self._cdv
        }

    def _combo(self, operand):
        if 0 <= operand < 8:
            if 0 <= operand <= 3:
                return operand
            elif operand == 4:
                return self._register_a
            elif operand == 5:
                return self._register_b
            elif operand == 6:
                return self._register_c
        assert False, "Invalid operand"
        return 0

    def _adv(self, operand):
        self._register_a = self._register_a >> self._combo(operand)

    def _bxl(self, operand):
        self._register_b ^= operand

    def _bst(self, operand):
        self._register_b = self._combo(operand) & 7

    def _jnz(self, operand):
        if self._register_a:
            self._instruction_pointer = operand

    def _bxc(self, operand):
        self._register_b ^= self._register_c

    def _out(self, operand):
        self._output.append(self._combo(operand) & 7)

    def _bdv(self, operand):
        self._register_b = self._register_a >> self._combo(operand)

    def _cdv(self, operand):
        self._register_c = self._register_a >> self._combo(operand)

    def _print_state(self):
        print('\033[H', end='')
        print(f"A {self._register_a} B {self._register_b} C {self._register_c}", ' '*20)
        for i in range(0, len(self._program), 2):
            if self._instruction_pointer == i:
                print(" > ", end='')
            else:
                print("   ", end='')
            print(f"{self._program[i]} {self._program[i+1]}", ' '*20)

    def run(self):
        self._instruction_pointer = 0
        self._output = []
        while self._instruction_pointer < len(self._program)-1:
            # self._print_state()
            opcode = int(self._program[self._instruction_pointer])
            operand = int(self._program[self._instruction_pointer+1])
            self._instruction_pointer += 2
            self._opcodes[opcode](operand)
        # print(','.join(map(str, self._output)))

    def set_a(self, a):
        self._register_a = a

    def get_output(self):
        # if len(self._output) != 16: exit()
        # return ','.join(map(str, self._output))
        return self._output

def main():
    program_information = read_aoc('aoc17.text')
    a, b, c = 0, 0, 0
    program = []
    test = ""

    for line in program_information:
        register_a_str = "Register A: "
        register_b_str = "Register B: "
        register_c_str = "Register C: "
        program_str = "Program: "
        if line[:len(register_a_str)] == register_a_str:
            a = int(line[len(register_a_str):])
        elif line[:len(register_b_str)] == register_b_str:
            b = int(line[len(register_b_str):])
        elif line[:len(register_c_str)] == register_c_str:
            c = int(line[len(register_c_str):])
        elif line[:len(program_str)] == program_str:
            program = line[len(program_str):].strip().split(',')
            test = line[len(program_str):].strip()

    computer = Computer(a, b, c, program)
    print('\033[2J\033[H')
    # 2,4 1,7 7,5 4,1 1,4 5,5 0,3 3,0
    # b -> 0:(7-128-), 1, 2, 3, 4, 5, 6, 7
    # 2 4 - bst a (b = a % 8)       |
    # 1 7 - bxl 7 (b = b ^ 7)       | b =
    # 7 5 - cdv b (c = a >> b)    | a *
    # 4 1 - bxc _ (b = b ^ c)       | c = 4         |
    # 1 4 - bxl 4 (b = b ^ 4)       | 8 -> b = 12   | 3 -> b = 7
    # 5 5 - out b (    b % 8 ->)    | 0 -> b = 8    | 3 -> b = 3
    # 0 3 - adv 3 (a = a >> 3)       | a * 8         |
    # 3 0 - jnz 0
    match = list(map(int, program))
    next = [0]
    for i in range(len(match)):
        found = []
        for n in next:
            for j in range(n, n+9):
                computer.set_a(j)
                computer.run()
                if computer.get_output() == match[-(i+1):]:
                    print("Success:", j, computer.get_output(), match[-(i+1):])
                    found.append(j << 3)
        next = found

    exit()
    for a in range(107_414_651_459_884, 107_414_651_659_884, 1):
        print('\033[H', end='')
        print(a)
        computer.set_a(a)
        computer.run()
        print(computer.get_output())
        print(test)
        if computer.get_output() == test:
            print(a)
            break

def read_aoc(filename):
    with open(filename, 'r') as aoc_file:
        input = aoc_file.read().splitlines()
        return input

if __name__ == '__main__':
    main()
