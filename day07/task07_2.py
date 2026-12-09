import re
from z3 import Real, Solver, Or, sat

def create_solver(raw: str):
    solver = Solver()
    variables = {}

    def get_node(l: str):
        if l not in variables:
            variables[l] = Real(f"{l}_x"), Real(f"{l}_y")
        return variables[l]

    for line in raw.split("\n"):
        if match := re.search(r'^(\w+) is at (\d+),(\d+)$', line):
            label = match.group(1)
            x, y = int(match.group(2)), int(match.group(3))
            px, py = get_node(label)
            solver.add(px == x, py == y)

        elif match := re.search(r'^(\w+) is ([+\-\d]+),([+\-\d]+) from (\w+)$', line):
            label = match.group(1)
            dx, dy = int(match.group(2)), int(match.group(3))
            relative_label = match.group(4)

            x, y = get_node(label)
            rx, ry = get_node(relative_label)

            solver.add(x == dx + rx, y == dy + ry)

        elif match := re.search(r'^(\w+) is between (\w+) and (\w+)$', line):
            label = match.group(1)
            label_a = match.group(2)
            label_b = match.group(3)

            px, py = get_node(label)
            ax, ay = get_node(label_a)
            bx, by = get_node(label_b)

            solver.add(2 * px == ax + bx, 2 * py == ay + by)

        else:
            raise ValueError("Invalid option")

    return solver, variables


def main():
    input_file = "input.txt"
    label = "X"

    with open(input_file,  "r") as f:
        raw = f.read()

    solver, variables = create_solver(raw)

    assert solver.check() == sat, "Instructions are contradictory"

    model = solver.model()
    px, py = variables[label]
    x, y = model.eval(px).as_long(), model.eval(py).as_long()
    print(f"{x},{y}")










main()