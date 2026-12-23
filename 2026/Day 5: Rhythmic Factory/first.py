from itertools import product


def parse_button(button_press, value):
    #    print(f"parse_button({button_press},{value})")
    button: str = button_press.removeprefix("[").removesuffix("]")
    if button == "oct":
        value = int(format(value, "o"))
    elif button == "bksp":
        try:
            value = int(str(value)[:-1])
        except ValueError:
            value = 0
    elif button.startswith("*"):
        value = value * int(button.removeprefix("*"))
    elif button.startswith("/"):
        value = value // int(button.removeprefix("/"))
    elif "->" in button:
        buttons = button.split("->")
        value = int(str(value).replace(buttons[0], buttons[1]))
    else:
        value = int(str(value) + button)
    return value


buttons = []
with open("puzzle_input") as buttons_file:
    buttons = buttons_file.readline().split()
    final_results = set()
    for sequences in [product(buttons, repeat=r) for r in range(1, 4)]:
        for sequence in sequences:
            result = 0
            for button_press in sequence:
                result = parse_button(button_press, result)
            if result > 0:
                # print(list(sequence), "=", result)
                final_results.add(result)
    print(sum(final_results))
