from collections import defaultdict

# FILE = "test.txt"
# POINTS = [
#     # id, (x, y)
#     (1, (11, 20)),
#     (2, (10, 22)),
#     (3, (12, 20))
# ]
# POINT_ID =  7

FILE = "input.txt"
POINTS = [
    (1, (47,30)),
    (2, (29,59)),
    (3, (56,35)),
]
POINT_ID = 2026

GraphType =  list[tuple[int, list[int], tuple[int, int]]]
MapType = list[list[int]]

def min_connections_with_verts(graph: GraphType, neighbours: list[int], pool: set[int]):
    for u, vs in graph:
        if u in pool and all(v in vs for v in neighbours):
            return u
    return None

def get_relative_cords(map: MapType, id: int) -> tuple[int, int]:
    for x in range(len(map)):
        for y in range(len(map)):
            if map[x][y] == id:
                return x, y
    raise ValueError("ID not found")

def find_points(map: MapType):

    functions = [
        lambda x, y: (x, y),
        lambda x, y: (1-x, y),
        lambda x, y: (x, 1-y),
        lambda x, y: (1-x, 1-y),
        lambda x, y: (y, x),
        lambda x, y: (1 - y, x),
        lambda x, y: (y, 1 - x),
        lambda x, y: (1 - y, 1 - x),
    ]

    for f in functions:
        cords = []
        for id, (x, y) in POINTS:
            rx, ry = get_relative_cords(map, id)
            cx, cy = x - f(rx, ry)[0], y - f(rx, ry)[1]
            cords.append((cx, cy))


        cx0, cy0 = cords[0]
        if all(cx0 == cx and cy0 == cy for cx, cy in cords):
            print("yay")
            return f, (cx0, cy0)
    raise ValueError("No function matched")

def main():
    with open(FILE, "r") as f:
        raw = f.read().split("\n")

    G = defaultdict(lambda :[])

    for line in raw:
        u, vs = line.split("-")
        for v in vs.split(","):
            G[int(u)].append(int(v))
            G[int(v)].append(int(u))

    GG = sorted(list(G.items()), key=lambda x:len(x[1]))

    num_of_v = len(G)
    axis_size = int(num_of_v**0.5)
    # half_size = (axis_size+1)//2


    print(GG)
    A = [[None for _ in range(axis_size)] for _ in range(axis_size)]
    available_vertexes = {u for u, _ in GG}
    print(available_vertexes)

    for x in range(axis_size):
        for y in range(axis_size):
            neighbours = []
            if x-1 >= 0:
                neighbours.append(A[x-1][y])
            if y-1 >= 0:
                neighbours.append(A[x][y-1])

            u = min_connections_with_verts(GG, neighbours, available_vertexes)
            A[x][y] = u
            available_vertexes.remove(u)

    for line in A:
        print(line)

    f, (cx, cy) = find_points(A)
    rx, ry = get_relative_cords(A, POINT_ID)
    x = f(rx, ry)[0] + cx
    y = f(rx, ry)[1] + cy
    print(x, y)

main()