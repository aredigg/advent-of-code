
# Button A - 3 tokens, B - 1 token

class Machine:
    def __init__(self, id):
        self._id = id
        self._button_a = (0, 0)
        self._button_b = (0, 0)
        self._price_target = (-1, -1)
        self._position = (0, 0)
        self._token_credit = 0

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

    def grab_price(self):
        return self._position == self._price_target

    def __str__(self) -> str:
        return f"ID {self._id}: A {self._button_a}, B {self._button_b}, Price {self._price_target}, current {self._position}, credits {self._token_credit}"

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
    total_tokens = 0
    for machine in machines:
        print(machine)
        token_used = -400
        a, b = 0, 0
        best_option = (0, 0, -400)
        for ia in range(100):
            for ib in range(100):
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
        if token_used > -400:
            print(best_option)
            total_tokens += token_used
        else:
            print("Not possible")
    print(f"Token required {total_tokens}")
