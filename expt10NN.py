import networkx as nx
import matplotlib.pyplot as plt

# =====================================================
# STORE STEPS
# =====================================================

steps1 = []
steps2 = []

# =====================================================
# HAMILTONIAN CIRCUIT USING BACKTRACKING
# =====================================================

# =====================================================
# HAMILTONIAN CIRCUIT USING BACKTRACKING
# =====================================================
# =====================================================
# HAMILTONIAN CIRCUIT USING BACKTRACKING
# =====================================================

def hamiltonian_circuit(G, steps):

    n = len(G.nodes())

    visited_steps = set()

    def add_step(path):

        tup = tuple(path)

        if tup not in visited_steps:
            visited_steps.add(tup)
            steps.append(path.copy())

    def solve(path):

        add_step(path)

        # Hamiltonian circuit completed
        if len(path) == n:

            if G.has_edge(path[-1], path[0]):

                final_path = path + [path[0]]

                add_step(final_path)

                return final_path

            return None

        # REMOVE DUPLICATE NEIGHBOR EXPLORATION
        for neighbor in set(G.neighbors(path[-1])):

            if neighbor not in path:

                path.append(neighbor)

                result = solve(path)

                if result:
                    return result

                path.pop()

        return None

    for start in G.nodes():

        result = solve([start])

        if result:
            return result

    return None

# =====================================================
# GRAPH 1
# =====================================================

G1 = nx.Graph()

nodes = ["A", "B", "C", "D", "E", "F"]

edges1 = [("A", "B"), ("A", "C"), ("B", "D"),
          ("C", "E"), ("E", "F"), ("D", "F"),
          ("A", "F"), ("B", "C"), ("B", "E"),
          ("C", "D")]

G1.add_nodes_from(nodes)
G1.add_edges_from(edges1)

pos1 = {"A": (0, 2), "B": (0, 0), "C": (2, 2),
        "D": (2, -0.2), "E": (4, 1.2), "F": (4, -0.2)}

straight_edges1 = [("A", "B"), ("A", "C"), ("B", "D"),
                   ("C", "E"), ("E", "F"), ("D", "F"),
                   ("A", "F"), ("B", "C")]

cycle1 = hamiltonian_circuit(G1, steps1)

print("Graph 1 Hamiltonian Circuit:")
print(" -> ".join(cycle1))

# =====================================================
# GRAPH 1 STEPS PAGE
# =====================================================

cols = 3
rows = (len(steps1) + cols - 1) // cols

fig1, axes1 = plt.subplots(rows, cols, figsize=(18, rows * 5))

axes1 = axes1.flatten()

for i, step in enumerate(steps1):

    ax = axes1[i]

    nx.draw_networkx_nodes(G1, pos1,
                           node_size=1000,
                           node_color="white",
                           edgecolors="black",
                           ax=ax)

    nx.draw_networkx_labels(G1, pos1, ax=ax)

    nx.draw_networkx_edges(G1, pos1,
                           edgelist=straight_edges1,
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G1, pos1,
                           edgelist=[("B", "E")],
                           connectionstyle="arc3,rad=0.25",
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G1, pos1,
                           edgelist=[("C", "D")],
                           connectionstyle="arc3,rad=-0.25",
                           width=2,
                           ax=ax)

    step_edges = list(zip(step, step[1:]))

    for u, v in step_edges:

        if (u, v) in [("B", "E"), ("E", "B")]:

            nx.draw_networkx_edges(
                G1, pos1,
                edgelist=[(u, v)],
                connectionstyle="arc3,rad=0.25",
                edge_color="red",
                width=4,
                ax=ax
            )

        elif (u, v) in [("C", "D"), ("D", "C")]:

            nx.draw_networkx_edges(
                G1, pos1,
                edgelist=[(u, v)],
                connectionstyle="arc3,rad=-0.25",
                edge_color="red",
                width=4,
                ax=ax
            )

        else:

            nx.draw_networkx_edges(
                G1, pos1,
                edgelist=[(u, v)],
                edge_color="red",
                width=4,
                ax=ax
            )

    ax.set_title(f"Step {i+1}: {' -> '.join(step)}")
    ax.axis("off")

for j in range(len(steps1), len(axes1)):
    axes1[j].axis("off")

fig1.suptitle("Graph 1 Hamiltonian Circuit Steps", fontsize=0)

plt.tight_layout()
plt.show()


# =====================================================
# GRAPH 2
# =====================================================

G2 = nx.MultiGraph()

edges2 = [("A", "B"), ("A", "B"), ("A", "C"), ("B", "C"),
          ("A", "D"), ("B", "F"), ("C", "D"),
          ("C", "E"), ("C", "E"), ("C", "F"),
          ("D", "E"), ("E", "F"), ("D", "F")]

G2.add_nodes_from(nodes)
G2.add_edges_from(edges2)

pos2 = {"A": (0, 2), "B": (0, 0), "C": (2, 1),
        "D": (4, 2), "E": (5, 1), "F": (4, 0)}

straight_edges2 = [("A", "C"), ("B", "C"), ("A", "D"),
                   ("B", "F"), ("C", "D"), ("C", "F"),
                   ("D", "E"), ("E", "F"), ("D", "F")]

G2_simple = nx.Graph()

G2_simple.add_nodes_from(nodes)

G2_simple.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("B", "C"),
    ("A", "D"),
    ("B", "F"),
    ("C", "D"),
    ("C", "E"),
    ("C", "F"),
    ("D", "E"),
    ("E", "F"),
    ("D", "F")
])

cycle2 = hamiltonian_circuit(G2_simple, steps2)

print("\nGraph 2 Hamiltonian Circuit:")
print(" -> ".join(cycle2))

# =====================================================
# GRAPH 2 STEPS PAGE
# =====================================================

cols = 3
rows = (len(steps2) + cols - 1) // cols

fig2, axes2 = plt.subplots(rows, cols, figsize=(18, rows * 5))

axes2 = axes2.flatten()

for i, step in enumerate(steps2):

    ax = axes2[i]

    nx.draw_networkx_nodes(G2, pos2,
                           node_size=1000,
                           node_color="white",
                           edgecolors="black",
                           ax=ax)

    nx.draw_networkx_labels(G2, pos2, ax=ax)

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=straight_edges2,
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=[("A", "B")],
                           connectionstyle="arc3,rad=0.3",
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=[("A", "B")],
                           connectionstyle="arc3,rad=-0.3",
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=[("C", "E")],
                           connectionstyle="arc3,rad=0.25",
                           width=2,
                           ax=ax)

    nx.draw_networkx_edges(G2, pos2,
                           edgelist=[("C", "E")],
                           connectionstyle="arc3,rad=-0.25",
                           width=2,
                           ax=ax)

    step_edges = list(zip(step, step[1:]))

    for u, v in step_edges:

        if (u, v) in [("A", "B"), ("B", "A")]:

            nx.draw_networkx_edges(
                G2, pos2,
                edgelist=[(u, v)],
                connectionstyle="arc3,rad=0.3",
                edge_color="red",
                width=4,
                ax=ax
            )

        elif (u, v) in [("C", "E"), ("E", "C")]:

            nx.draw_networkx_edges(
                G2, pos2,
                edgelist=[(u, v)],
                connectionstyle="arc3,rad=0.25",
                edge_color="red",
                width=4,
                ax=ax
            )

        else:

            nx.draw_networkx_edges(
                G2, pos2,
                edgelist=[(u, v)],
                edge_color="red",
                width=4,
                ax=ax
            )

    ax.set_title(f"Step {i+1}: {' -> '.join(step)}")
    ax.axis("off")

for j in range(len(steps2), len(axes2)):
    axes2[j].axis("off")

fig2.suptitle("Graph 2 Hamiltonian Circuit Steps", fontsize=0)

plt.tight_layout()
plt.show()