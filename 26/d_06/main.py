import re
from collections import deque
from pathlib import Path

import networkx as nx
import numpy as np

lines = {}
nodes = []

def q2():
    corner = next(n for n in G.nodes() if G.degree(n) == 2)
    pos = {corner: (0, 0)}
    used = {(0, 0): corner}
    queue = deque([corner])

    dirs = [(1, 0), (0, -1), (-1, 0), (0, 1)]  # Right, Down, Left, Up

    while queue:
        curr = queue.popleft()
        x, y = pos[curr]
        for nxt in G.neighbors(curr):
            if nxt in pos:
                continue
            best_cell = max(
                ((x + dx, y + dy) for dx, dy in dirs if (x + dx, y + dy) not in used),
                key=lambda c: sum(
                    used.get((c[0] + ax, c[1] + ay)) in G[nxt] for ax, ay in dirs
                )
            )
            pos[nxt] = best_cell
            used[best_cell] = nxt
            queue.append(nxt)

    pos = transform_grid(pos, targets = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    })

    print("2026", pos["2026"])

    # nx.draw(G, pos=pos, with_labels=True, node_color="lightblue", edge_color="gray", font_weight="bold")
    # plt.show()


def q1():
    print(nx.center(G))

    # nx.draw(G, with_labels=True, node_color="lightblue", edge_color="gray", font_weight="bold")
    # plt.show()


def transform_grid(pos, targets):
    nodes = list(targets.keys())
    src = np.array([[pos[n][0], pos[n][1], 1] for n in nodes], dtype=float)
    dst = np.array([targets[n] for n in nodes], dtype=float)

    M = np.linalg.solve(src, dst)

    return {
        node: (round(val[0]), round(val[1]))
        for node, (x, y) in pos.items()
        for val in [np.array([x, y, 1]) @ M]
    }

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

q1()
q2()
