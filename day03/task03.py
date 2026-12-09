with open("input.txt", "r") as f:
    input = f.read()

input = "".join([c if c in "#." else "" for c in input])
print(input)
size = int(len(input)**0.5)
print(size)

def is_tree(x: int, y:int) -> bool:
    if 0 <= x < size and 0 <= y < size:
        return input[x * size + y] == "#"
    return False

def get_corners(i: int, j: int, x: int, y: int) -> tuple:
    dx = x - i
    dy = y - j
    if (dx - dy) % 2 == 1 or (dx + dy)%2 == 1:
        raise ValueError("Not a square")
    return tuple(sorted((
        (i, j),
        (i + dx, j + dy),
        (i + (dx - dy)//2, j + (dx+dy)//2),
        (i + (dx+dy)//2, j + (dy-dx)//2))
    ))

def is_valid_square(i: int, j:int, x: int, y: int) -> bool:
    if i == x and j == y:
        return False

    try:
        corners = get_corners(i, j, x, y)
    except ValueError:
        return False

    for a, b in corners:
        if not is_tree(a, b):
            return False
    return True


number_of_trees = 0
squares = set()
for i in range(size):
    for j in range(size):
        for x in range(size):
            for y in range(size):
                if is_valid_square(i, j, x, y):
                    square = get_corners(i, j, x, y)
                    if square not in squares:
                        squares.add(square)
                        number_of_trees += 1

print(number_of_trees)


