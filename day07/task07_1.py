import sys
import re
from collections import defaultdict
from enum import Enum

class NodeType(Enum):
    AT = 0
    RELATIVE = 1
    BETWEEN = 2


def get_order(graph: dict[str, list[str]]) -> list[str]:
    queue = ["SHOVEL"]
    order = []

    while len(queue) > 0:
        u = queue.pop(0)
        if u not in order:
            order.append(u)
            queue.extend(graph[u])

    print(order)
    print(graph)
    return order[::-1]

def main():
    input_file = sys.argv[1]
    with open(input_file,  "r") as f:
        raw = f.read()

    graph = defaultdict(lambda: [])
    nodes =  {}

    for line in raw.split("\n"):
        if match := re.search(r'([A-Z]+) is at (\d+),(\d+)', line):
            node_id = match.group(1)
            at_x, at_y = int(match.group(2)), int(match.group(3))
            nodes[node_id] = (NodeType.AT, (at_x, at_y))
        if match := re.search(r'([A-Z]+) is \+?([-\d]+),\+?([-\d]+) from ([A-Z]+)', line):
            node_id = match.group(1)
            diff_x, diff_y = int(match.group(2)), int(match.group(3))
            relative_node_id = match.group(4)
            graph[node_id].append(relative_node_id)
            nodes[node_id] = (NodeType.RELATIVE, (relative_node_id, diff_x, diff_y))
        if match := re.search(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line):
            node_id = match.group(1)
            node_a = match.group(2)
            node_b = match.group(3)
            graph[node_id].extend([node_a, node_b])
            nodes[node_id] = (NodeType.BETWEEN, (node_a, node_b))

    order = get_order(graph)
    print(order)
    locations = {}

    for node_id in order:
        node_type, params = nodes[node_id]
        if node_type == NodeType.AT:
            x, y = params
            locations[node_id] = (x, y)

        if node_type == NodeType.RELATIVE:
            relative_node_id, diff_x, diff_y = params
            relative_x, relative_y = locations[relative_node_id]
            locations[node_id] = (relative_x + diff_x, relative_y + diff_y)

        if node_type == NodeType.BETWEEN:
            node_a, node_b = params
            a_x, a_y = locations[node_a]
            b_x, b_y = locations[node_b]
            locations[node_id] = ((a_x + b_x) // 2, (a_y + b_y) // 2)

    x,y = locations["SHOVEL"]
    print(f"{x},{y}")

main()