import networkx as nx
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

nodes = ["A", "B", "C", "D", "E", "F"]

# ================= GRAPH 1 =================
G1 = nx.Graph()
G1.add_nodes_from(nodes)

edges1 = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("C", "E"),
    ("E", "F"),
    ("D", "F"),
    ("A", "F"),
    ("B", "C"),
    ("B", "E"),
    ("C", "D"),
]

G1.add_edges_from(edges1)

pos1 = {
    "A": (0, 2),
    "B": (0, 0),
    "C": (2, 2),
    "D": (2, -0.2),
    "E": (4, 1.2),
    "F": (4, -0.2)
}

v_labels1 = {node: f"v{i+1}" for i, node in enumerate(G1.nodes())}

edge_map1 = {}
for i, (u, v) in enumerate(G1.edges()):
    label = f"e{i+1}"
    edge_map1[(u, v)] = label
    edge_map1[(v, u)] = label

nx.draw(G1, pos1, ax=axes[0], with_labels=False,
        node_size=500, node_color="white", edgecolors="black")

nx.draw_networkx_labels(G1, pos1, labels=v_labels1, ax=axes[0])
nx.draw_networkx_edge_labels(G1, pos1,
                             edge_labels={(u, v): edge_map1[(u, v)] for u, v in G1.edges()},
                             ax=axes[0], font_size=8)

axes[0].set_title("Graph 1")
axes[0].axis("off")


# ================= GRAPH 2 =================
G2 = nx.MultiGraph()
G2.add_nodes_from(nodes)

edges2 = [
    ("A", "B"), ("A", "B"),
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"), ("C", "E"), ("C", "E"),
    ("C", "F"),
    ("D", "E"), ("E", "F"), ("D", "F"),
]

G2.add_edges_from(edges2)

pos2 = {
    "A": (0, 2),
    "B": (0, 0),
    "C": (2, 1),
    "D": (4, 2),
    "E": (5, 1),
    "F": (4, 0),
}

v_labels2 = {node: f"v{i+1}" for i, node in enumerate(G2.nodes())}

nx.draw_networkx_nodes(G2, pos2, ax=axes[1],
                       node_size=500, node_color="white", edgecolors="black")
nx.draw_networkx_labels(G2, pos2, labels=v_labels2, ax=axes[1])

straight_edges = [
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"), ("C", "F"),
    ("D", "F"),
    ("D", "E"),
    ("E", "F")
]

nx.draw_networkx_edges(G2, pos2, edgelist=straight_edges, ax=axes[1], width=2)

nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")],
                       connectionstyle="arc3,rad=0.35", ax=axes[1], width=2)
nx.draw_networkx_edges(G2, pos2, edgelist=[("A", "B")],
                       connectionstyle="arc3,rad=-0.35", ax=axes[1], width=2)

nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")],
                       connectionstyle="arc3,rad=0.3", ax=axes[1], width=2)
nx.draw_networkx_edges(G2, pos2, edgelist=[("C", "E")],
                       connectionstyle="arc3,rad=-0.3", ax=axes[1], width=2)

edge_map2 = {}
edge_labels2 = {}
i = 1
for u, v, k in G2.edges(keys=True):
    label = f"e{i}"
    edge_map2[(u, v, k)] = label
    edge_labels2[(u, v, k)] = label
    i += 1

nx.draw_networkx_edge_labels(G2, pos2, edge_labels=edge_labels2,
                             ax=axes[1], font_size=8)

axes[1].set_title("Graph 2")
axes[1].axis("off")

plt.tight_layout()
plt.show()

# ================= EULERIAN CIRCUIT (EDGE-BASED OUTPUT) =================

print("\n===== EULERIAN CIRCUIT (WITH EDGES) =====")


# ---------- GRAPH 1 ----------
print("\nGRAPH 1")

if nx.is_eulerian(G1):
    print("Eulerian Circuit Exists")

    circuit1 = list(nx.eulerian_circuit(G1))

    for u, v in circuit1:
        e = edge_map1.get((u, v)) or edge_map1.get((v, u))
        print(f"{v_labels1[u]} --{e}--> {v_labels1[v]}")

else:
    print("Eulerian Circuit DOES NOT Exist")


# ---------- GRAPH 2 ----------
print("\nGRAPH 2")

if nx.is_eulerian(G2):
    print("Eulerian Circuit Exists")

    circuit2 = list(nx.eulerian_circuit(G2, keys=True))

    for u, v, k in circuit2:
        e = edge_map2.get((u, v, k)) or edge_map2.get((v, u, k))
        print(f"{v_labels2[u]} --{e}--> {v_labels2[v]}")

else:
    print("Eulerian Circuit DOES NOT Exist")


if nx.is_eulerian(G2):

    circuit2 = list(nx.eulerian_circuit(G2, keys=True))

    plt.figure(figsize=(6, 5))

    nx.draw_networkx_nodes(G2, pos2, node_size=500, node_color="white", edgecolors="black")
    nx.draw_networkx_labels(G2, pos2, labels=v_labels2)

    nx.draw_networkx_edges(G2, pos2, width=1, alpha=0.3)

    euler_edge_labels = {}

    for (u, v, k) in circuit2:
        e = edge_map2.get((u, v, k)) or edge_map2.get((v, u, k))

        nx.draw_networkx_edges(
            G2,
            pos2,
            edgelist=[(u, v)],
            width=3
        )

        euler_edge_labels[(u, v)] = e

    nx.draw_networkx_edge_labels(
        G2,
        pos2,
        edge_labels=euler_edge_labels,
        font_color="red",
        font_size=10
    )

    plt.title("Eulerian Circuit (Graph 2)")
    plt.axis("off")
    plt.show()

else:
    print("Graph 2 has no Eulerian Circuit")