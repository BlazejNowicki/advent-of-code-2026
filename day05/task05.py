from functools import reduce

from operators import Operator, OperatorFactory, Max4Digits


def reachable_numbers(operators: list[Operator], max_steps=None) -> list:
    reached_numbers = set()
    labels = {}
    queue = [
        (0, 0, "")
    ]
    while len(queue) > 0:
        queue.sort(reverse=True)
        (steps, x, label) = queue.pop()
        if x not in reached_numbers:
            reached_numbers.add(x)
            labels[x] = label

            if max_steps is None or steps < max_steps:
                for operator in operators:
                    queue.append(
                        (steps+1, operator.use(x), label + str(operator))
                    )

    # for n in sorted(reached_numbers):
    #     print(f"{n} - {labels[n]}")
    return sorted(reached_numbers)

def main():
    with open("input.txt", "r") as f:
        raw = f.read().split(" ")

    factory = OperatorFactory()
    parsed_operators = [factory.get_operator(item) for item in raw]
    limited_operators = [Max4Digits(o) for o in parsed_operators]
    print(limited_operators)
    numbers = reachable_numbers(limited_operators)
    print(numbers)
    print(sum(numbers))


main()
