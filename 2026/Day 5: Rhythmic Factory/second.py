from collections import deque


def parse_button(button_press, value):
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


def limit_value(button_press, value):
    previous_value = value
    new_value = parse_button(button_press, value)
    if new_value > 9999:
        return previous_value
    return new_value


buttons = []
with open("puzzle_input") as buttons_file:
    buttons = buttons_file.readline().split()
    final_results = set()
    queue = deque([0])
    # BFS
    while queue:
        value = queue.popleft()
        for button_press in buttons:
            result = limit_value(button_press, value)
            if result not in final_results:
                final_results.add(result)
                queue.append(result)
    print(sum(final_results))
