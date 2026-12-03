
# Button A - 3 tokens, B - 1 token
#
# maths:
    # sympy

from mpmath.libmp.libelefun import machin
from sympy import symbols, Eq, solve
from sympy.core.evalf import INF

class Machine:
    def __init__(self, id):
        self._id = id
        self._button_a = (0, 0)
        self._button_b = (0, 0)
        self._price_target = (-1, -1)
        self._position = (0, 0)
        self._token_credit = 0
        self._adjustment = 10_000_000_000_000
        self._target = (0,0)

    def interpret_line(self, line):
        if line[:9] == "Button A:":
            self._button_a = self._config_update(line[9:])
        elif line[:9] == "Button B:":
            self._button_b = self._config_update(line[9:])
        elif line[:6] == "Prize:":
            self._price_target = self._config_update(line[6:])
        elif line.strip() == "":
            return True
        else:
            print(f"Unknown configuration option: {line}")
        return False

    def _config_update(self, parameters):
        cfg_parameters = parameters.strip().split(', ')
        x, y = 0, 0
        for cfg in cfg_parameters:
            if cfg[:1].strip() == 'X':
                x = int(cfg[2:].strip())
            if cfg[:1].strip() == 'Y':
                y = int(cfg[2:].strip())
        return (x, y)

    def price_adjustment(self):
        x, y = self._price_target
        x +=  self._adjustment
        y += self._adjustment
        self._price_target = (x, y)
        self._target = self._find_scalars(self._button_a, self._button_b, self._price_target)

    def _move_position(self, delta):
        x, y = self._position
        dx, dy = delta
        self._position = (x+dx, y+dy)
        return self._position == self._price_target

    def push_button_a(self):
        self._token_credit -= 3
        return self._move_position(self._button_a)

    def push_button_b(self):
        self._token_credit -= 1
        return self._move_position(self._button_b)

    def reset_machine(self):
        self._position = (0, 0)
        self._token_credit = 0

    def get_credit(self):
        return self._token_credit

    def _is_whole_number(self, value):
        return abs(value - round(value)) < 1e-9
        # return isinstance(value, int) or (isinstance(value, float) and value.is_integer())

    def get_target_credit(self):
        A, B = self._target
        if self._is_whole_number(A) and self._is_whole_number(B):
            return A*3+B
        return 0 #-INF

    def grab_price(self):
        return self._position == self._price_target

    def _find_scalars(self, vector_a, vector_b, result_vector):
        x, y = symbols('x y')
        a1, a2 = vector_a
        b1, b2 = vector_b
        r1, r2 = result_vector
        eq1 = Eq(a1 * x + b1 * y, r1)
        eq2 = Eq(a2 * x + b2 * y, r2)
        solution = solve((eq1, eq2), (x, y))
        x_value = solution[x]
        y_value = solution[y]
        return x_value, y_value

    def __str__(self) -> str:
        return f"ID {self._id}: A {self._button_a}, B {self._button_b}, Price {self._price_target}, current {self._position}, credits {self._token_credit}, target = {self._target}"

with open('aoc13.text', 'r') as aoc_file:
    machine_configurations = aoc_file.readlines()
    machines = []
    machine_id = 0
    current_machine = Machine(machine_id)
    for line in machine_configurations:
        if current_machine.interpret_line(line):
            machines.append(current_machine)
            machine_id += 1
            current_machine = Machine(machine_id)
    machines.append(current_machine)
    total_tokens = 0
    total_target_tokens = 0
    for machine in machines:
        machine.price_adjustment()
        total_target_tokens += machine.get_target_credit()
        print(machine)
        for attempts in [1]:
            token_used = -(4*attempts)
            a, b = 0, 0
            best_option = (0, 0, -(4*attempts))
            for ia in range(attempts):
                for ib in range(attempts):
                    machine.reset_machine()
                    for ca in range(ia):
                        a = ca+1
                        if machine.push_button_a() == True:
                            break
                    if machine.grab_price() == False:
                        for cb in range(ib):
                            b = cb+1
                            if machine.push_button_b() == True:
                                break
                    if machine.grab_price():
                        if machine.get_credit() > token_used:
                            token_used = machine.get_credit()
                            best_option = (a, b, token_used)
            if token_used > -(4*attempts):
                print(best_option)
                total_tokens += token_used
                break
            else:
                print("Not possible")
    print(f"Token required {total_tokens}")
    print(f"Target token required {total_target_tokens}")
