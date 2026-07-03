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


# ================= STRING BUILDER =================
def build_walk_string(path_nodes, edge_map, v_labels):
    result = []
    for i in range(len(path_nodes) - 1):
        u = path_nodes[i]
        v = path_nodes[i + 1]

        if (u, v) in edge_map:
            e = edge_map[(u, v)]
        elif (v, u) in edge_map:
            e = edge_map[(v, u)]
        else:
            continue

        result.append(f"{v_labels[u]} {e}")

    result.append(v_labels[path_nodes[-1]])
    return " ".join(result)


# ================= OUTPUT =================
# print("\n===== GRAPH 1 =====")

# walk_nodes1 = list(nx.dfs_preorder_nodes(G1, source="A"))
# print("Walk:", build_walk_string(walk_nodes1, edge_map1, v_labels1))

# trail_edges1 = list(nx.edge_dfs(G1, source="A"))
# trail_nodes1 = [trail_edges1[0][0]]
# for u, v in trail_edges1:
#     if trail_nodes1[-1] == u:
#         trail_nodes1.append(v)
#     else:
#         trail_nodes1.append(u)

# print("Trail:", build_walk_string(trail_nodes1, edge_map1, v_labels1))

# path_nodes1 = nx.shortest_path(G1, source="A", target="F")
# print("Path:", build_walk_string(path_nodes1, edge_map1, v_labels1))


# print("\n===== GRAPH 2 =====")

# walk_nodes2 = list(nx.dfs_preorder_nodes(G2, source="A"))
# walk_str2 = " ".join([f"v{nodes.index(n)+1}" for n in walk_nodes2])
# print("Walk:", walk_str2)

# trail_edges2 = list(nx.edge_dfs(G2, source="A"))
# trail_str2 = []
# for u, v, k in trail_edges2:
#     trail_str2.append(f"v{nodes.index(u)+1} e{k+1}")
# trail_str2.append(f"v{nodes.index(trail_edges2[-1][1])+1}")
# print("Trail:", " ".join(trail_str2))

# path_nodes2 = nx.shortest_path(G2, source="A", target="F")
# path_str2 = " ".join([f"v{nodes.index(n)+1}" for n in path_nodes2])
# print("Path:", path_str2)

# print("\n===== CLOSED FORMS =====")

# ---------- GRAPH 1 ----------
print("\nGRAPH 1")

cycles1 = nx.cycle_basis(G1)

if cycles1:
    cycle = cycles1[0]
    cycle.append(cycle[0])

    closed_walk1 = build_walk_string(cycle, edge_map1, v_labels1)
    print("Closed Walk:", closed_walk1)

    print("Closed Path:", closed_walk1)

trail_edges1 = list(nx.edge_dfs(G1, source="A"))
trail_nodes1 = [trail_edges1[0][0]]

for u, v in trail_edges1:
    if trail_nodes1[-1] == u:
        trail_nodes1.append(v)
    else:
        trail_nodes1.append(u)

if trail_nodes1[0] != trail_nodes1[-1]:
    trail_nodes1.append(trail_nodes1[0])

closed_trail1 = build_walk_string(trail_nodes1, edge_map1, v_labels1)
print("Closed Trail:", closed_trail1)


# ---------- GRAPH 2 ----------
print("\nGRAPH 2")

G2_simple = nx.Graph(G2)
cycles2 = nx.cycle_basis(G2_simple)

if cycles2:
    cycle2 = cycles2[0]
    cycle2.append(cycle2[0])

    closed_walk2 = " ".join([f"v{nodes.index(n)+1}" for n in cycle2])
    print("Closed Walk:", closed_walk2)

    print("Closed Path:", closed_walk2)

trail_edges2 = list(nx.edge_dfs(G2, source="A"))
trail_str2 = []

for u, v, k in trail_edges2:
    trail_str2.append(f"v{nodes.index(u)+1} e{k+1}")

trail_str2.append(f"v{nodes.index(trail_edges2[-1][1])+1}")

if trail_str2[0].split()[0] != trail_str2[-1]:
    trail_str2.append(trail_str2[0].split()[0])

print("Closed Trail:", " ".join(trail_str2))