import re
from pathlib import Path

import networkx as nx

lines = {}
nodes = []

def q1():
    print(nx.center(G))


with open(Path(__file__).parent / "input_test.txt", "r") as file:
    while line := file.readline().strip():
        nodes.extend(re.findall(r'\d+', line))

        node, connected = line.split("-")
        connected_nodes = connected.split(",")

        lines[node] = connected_nodes

    G = nx.Graph()
    G.add_nodes_from(nodes)

    for node, conncted in lines.items():
        G.add_edges_from((node, c) for c in conncted)


print(lines)
print(set(nodes))

q1()
