import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms import isomorphism

G1 = nx.Graph()
G1.add_edges_from([
    (1, 2),
    (1, 3),
    (1, 5),
    (2, 3),
    (2, 4),
    (3, 4),
    (2, 5)
])

G2 = nx.Graph()
G2.add_edges_from([
    ("B","A"),
    ("B","D"),
    ("B","E"),
    ("C","A"),
    ("C","E"),
    ("D","A"),
    ("A","E")
])

pos_G1 = {
    1: (0, 3),
    2: (0, 2),
    3: (0.563, 2.193),
    4: (0, 1),
    5: (1.604, 1.644)
}

pos_G2 = {
    "B": (0, 3),
    "A": (4.234, 2.271),
    "C": (1.868, 2.415),
    "D": (2.452, 1.598),
    "E": (2, 0.8)
}

# plt.figure(figsize=(10, 6))

plt.subplot(1, 2, 1)
nx.draw(G1, pos_G1, with_labels=True, node_size=2000, node_color="yellow")
plt.title("Graph G1")

plt.subplot(1, 2, 2)
nx.draw(G2, pos_G2, with_labels=True, node_size=2000, node_color="red")
plt.title("Graph G2")



GM = isomorphism.GraphMatcher(G1, G2)


def graph_properties(G, name):
    print(f"\nProperties of {name}:")
    print(f"Number of vertices: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    print("Degrees of vertices:")
    for node, degree in G.degree():
        print(f"Node {node}: Degree {degree}")

    cycles = nx.cycle_basis(G)  
    print(f"Number of cycles: {len(cycles)}")
    print("Cycles and their lengths:")
    for i, cycle in enumerate(cycles, start=1):
        print(f"Cycle {i}: Nodes {cycle}, Length {len(cycle)}")

graph_properties(G1, "G1")
graph_properties(G2, "G2")


if GM.is_isomorphic():
    print("Graphs are Isomorphic")
    mapping = GM.mapping
    print("Bijection Mapping :")
    for k, v in mapping.items():
        print(f"{k}  ->  {v}")
else:
    print("Graphs are NOT Isomorphic")



plt.show()