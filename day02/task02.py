from collections import Counter, defaultdict

with open("input.txt", "r") as f:
    program = f.read()

char_to_move = {c: i for i, c in enumerate("roygbv")}

def preprocess_program(p: str) -> str:
    counter = Counter(p)
    m = defaultdict(lambda :0, counter.items())

    s = ""
    for c in "rvbgyo":
        s += c * m[c]
    return s



def number_of_steps(head: int, move: int) -> int:
    diff = move - head % 6
    if diff != 0:
        return diff % 6
    return 6


program = preprocess_program(program)
# print(program)
head = 0
for char in program:
    head += number_of_steps(head, char_to_move[char])
print(head)