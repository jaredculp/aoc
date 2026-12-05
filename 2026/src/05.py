import re
from collections import deque
from itertools import product
from functools import reduce

input = open("2026/inputs/05.txt").read()

buttons = [
    *[(x, "append") for x in re.findall(r"\[(\d+)\]", input)],
    *[(x, "multiply") for x in re.findall(r"\[\*(\d+)\]", input)],
    *[(x, "divide") for x in re.findall(r"\[\/(\d+)\]", input)],
    *[(x, y, "replace") for x, y in re.findall(r"\[(\d+)->(\d+)\]", input)],
    (None, "oct"),
    (None, "bksp"),
]


def press_button(display, button):
    match button:
        case x, "append":
            return int(str(display) + x)
        case x, "multiply":
            return display * int(x)
        case x, "divide":
            return display // int(x)
        case x, y, "replace":
            return int(str(display).replace(x, y))
        case _, "oct":
            return int(format(display, "o"))
        case _, "bksp":
            if len(str(display)) == 1:
                return 0
            else:
                return int(str(display)[:-1])


print(
    sum(
        {
            reduce(press_button, p, 0)
            for i in range(4)
            for p in product(buttons, repeat=i)
        }
    )
)

q = deque([0])
visited = {0}
while q:
    display = q.popleft()
    for button in buttons:
        next_display = press_button(display, button)

        if next_display > 9999:
            continue

        if next_display not in visited:
            visited.add(next_display)
            q.append(next_display)
print(sum(visited))
