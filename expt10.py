import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.approximation import traveling_salesman_problem

fig, axes = plt.subplots(2, 2, figsize=(18, 12))

nodes = ["A", "B", "C", "D", "E", "F"]
G1 = nx.Graph()

edges1 = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("E", "F"), ("D", "F"), ("A", "F"), ("B", "C"), ("B", "E"), ("C", "D")]

G1.add_nodes_from(nodes)
G1.add_edges_from(edges1)

pos1 = {"A": (0, 2), "B": (0, 0), "C": (2, 2), "D": (2, -0.2), "E": (4, 1.2), "F": (4, -0.2)}

nx.draw_networkx_nodes(G1, pos1, ax=axes[0, 0], node_size=1000, node_color="white", edgecolors="black")
nx.draw_networkx_labels(G1, pos1, ax=axes[0, 0])

straight_edges1 = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("E", "F"), ("D", "F"), ("A", "F"), ("B", "C")]

nx.draw_networkx_edges(G1, pos1, edgelist=straight_edges1, width=2, ax=axes[0, 0])
nx.draw_networkx_edges(G1, pos1, edgelist=[("B", "E")], connectionstyle="arc3,rad=0.25", width=2, ax=axes[0, 0])
nx.draw_networkx_edges(G1, pos1, edgelist=[("C", "D")], connectionstyle="arc3,rad=-0.25", width=2, ax=axes[0, 0])

axes[0, 0].set_title("Original Graph 1")
axes[0, 0].axis("off")

cycle1 = traveling_salesman_problem(G1, cycle=True)

print("Graph 1 Hamiltonian Circuit:")
print(" -> ".join(cycle1))

nx.draw_networkx_nodes(G1, pos1, ax=axes[0, 1], node_size=1000, node_color="white", edgecolors="black")
nx.draw_networkx_labels(G1, pos1, ax=axes[0, 1])

nx.draw_networkx_edges(G1, pos1, edgelist=straight_edges1, width=2, ax=axes[0, 1])
nx.draw_networkx_edges(G1, pos1, edgelist=[("B", "E")], connectionstyle="arc3,rad=0.25", width=2, ax=axes[0, 1])
nx.draw_networkx_edges(G1, pos1, edgelist=[("C", "D")], connectionstyle="arc3,rad=-0.25", width=2, ax=axes[0, 1])

cycle_edges1 = list(zip(cycle1, cycle1[1:]))

for u, v in cycle_edges1:
    if (u, v) == ("B", "E") or (u, v) == ("E", "B"):
        nx.draw_networkx_edges(G1, pos1, edgelist=[(u, v)], connectionstyle="arc3,rad=0.25", edge_color="red", width=4, ax=axes[0, 1])
    elif (u, v) == ("C", "D") or (u, v) == ("D", "C"):
        nx.draw_networkx_edges(G1, pos1, edgelist=[(u, v)], connectionstyle="arc3,rad=-0.25", edge_color="red", width=4, ax=axes[0, 1])
    else:
        nx.draw_networkx_edges(G1, pos1, edgelist=[(u, v)], edge_color="red", width=4, ax=axes[0, 1])

axes[0, 1].set_title("Hamiltonian Circuit - Graph 1")
axes[0, 1].axis("off")

G2 = nx.MultiGraph()

edges2 = [("A", "B"), ("A", "B"), ("A", "C"), ("B", "C"), ("A", "D"), ("B", "F"), ("C", "D"), ("C", "E"), ("C", "E"), ("C", "F"), ("D", "E"), ("E", "F"), ("D", "F")]

G2.add_nodes_from(nodes)
G2.add_edges_from(edges2)

pos2 = {"A": (0, 2), "B": (0, 0), "C": (2, 1), "D": (4, 2), "E": (5, 1), "F": (4, 0)}

nx.draw_networkx_nodes(G2, pos2, ax=axes[1, 0], node_size=1000, node_color="white", edgecolors="black")
nx.draw_networkx_labels(G2, pos2, ax=axes[1, 0])

straight_edges2 = [("A", "C"), ("B", "C"), ("A", "D"), ("B", "F"), ("C", "D"), ("C", "F"), ("D", "E"), ("E", "F"), ("D", "F")]

nx.draw_networkx_edges(G2, pos2, edgelist=straight_edges2, width=2, ax=axes[1, 0])
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")], connectionstyle="arc3,rad=0.3", width=2, ax=axes[1, 0])
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")], connectionstyle="arc3,rad=-0.3", width=2, ax=axes[1, 0])
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")], connectionstyle="arc3,rad=0.25", width=2, ax=axes[1, 0])
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")], connectionstyle="arc3,rad=-0.25", width=2, ax=axes[1, 0])

axes[1, 0].set_title("Original Graph 2")
axes[1, 0].axis("off")

G2_simple = nx.Graph(G2)

cycle2 = traveling_salesman_problem(G2_simple, cycle=True)

print("\nGraph 2 Hamiltonian Circuit:")
print(" -> ".join(cycle2))

nx.draw_networkx_nodes(G2, pos2, ax=axes[1, 1], node_size=1000, node_color="white", edgecolors="black")
nx.draw_networkx_labels(G2, pos2, ax=axes[1, 1])

nx.draw_networkx_edges(G2, pos2, edgelist=straight_edges2, width=2, ax=axes[1, 1])
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")], connectionstyle="arc3,rad=0.3", width=2, ax=axes[1, 1])
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")], connectionstyle="arc3,rad=-0.3", width=2, ax=axes[1, 1])
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")], connectionstyle="arc3,rad=0.25", width=2, ax=axes[1, 1])
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")], connectionstyle="arc3,rad=-0.25", width=2, ax=axes[1, 1])

cycle_edges2 = list(zip(cycle2, cycle2[1:]))

for u, v in cycle_edges2:
    if (u, v) == ("A", "B") or (u, v) == ("B", "A"):
        nx.draw_networkx_edges(G2, pos2, edgelist=[(u, v)], connectionstyle="arc3,rad=0.3", edge_color="red", width=4, ax=axes[1, 1])
    elif (u, v) == ("C", "E") or (u, v) == ("E", "C"):
        nx.draw_networkx_edges(G2, pos2, edgelist=[(u, v)], connectionstyle="arc3,rad=0.25", edge_color="red", width=4, ax=axes[1, 1])
    else:
        nx.draw_networkx_edges(G2, pos2, edgelist=[(u, v)], edge_color="red", width=4, ax=axes[1, 1])

axes[1, 1].set_title("Hamiltonian Circuit - Graph 2")
axes[1, 1].axis("off")

plt.tight_layout()
plt.show()