import networkx as nx
import matplotlib.pyplot as plt

# =====================================================
# CREATE MAIN FIGURE
# =====================================================

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

nodes = ["A", "B", "C", "D", "E", "F"]

# =====================================================
# GRAPH 1
# =====================================================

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

v_labels1 = {
    node: f"v{i+1}"
    for i, node in enumerate(G1.nodes())
}

edge_map1 = {}

for i, (u, v) in enumerate(G1.edges()):

    label = f"e{i+1}"

    edge_map1[(u, v)] = label
    edge_map1[(v, u)] = label

nx.draw(
    G1,
    pos1,
    ax=axes[0],
    with_labels=False,
    node_size=500,
    node_color="white",
    edgecolors="black"
)

nx.draw_networkx_labels(
    G1,
    pos1,
    labels=v_labels1,
    ax=axes[0]
)

nx.draw_networkx_edge_labels(
    G1,
    pos1,
    edge_labels={
        (u, v): edge_map1[(u, v)]
        for u, v in G1.edges()
    },
    ax=axes[0],
    font_size=8
)

axes[0].set_title("Graph 1")

axes[0].axis("off")


# =====================================================
# GRAPH 2
# =====================================================

G2 = nx.MultiGraph()

G2.add_nodes_from(nodes)

edges2 = [
    ("A", "B"), ("A", "B"),
    ("A", "C"), ("B", "C"),
    ("A", "D"), ("B", "F"),
    ("C", "D"),
    ("C", "E"), ("C", "E"),
    ("C", "F"),
    ("D", "E"),
    ("E", "F"),
    ("D", "F"),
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

v_labels2 = {
    node: f"v{i+1}"
    for i, node in enumerate(G2.nodes())
}

nx.draw_networkx_nodes(
    G2,
    pos2,
    ax=axes[1],
    node_size=500,
    node_color="white",
    edgecolors="black"
)

nx.draw_networkx_labels(
    G2,
    pos2,
    labels=v_labels2,
    ax=axes[1]
)

straight_edges = [
    ("A", "C"),
    ("B", "C"),
    ("A", "D"),
    ("B", "F"),
    ("C", "D"),
    ("C", "F"),
    ("D", "F"),
    ("D", "E"),
    ("E", "F")
]

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=straight_edges,
    ax=axes[1],
    width=2
)

# parallel A-B
nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("A", "B")],
    connectionstyle="arc3,rad=0.35",
    ax=axes[1],
    width=2
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("A", "B")],
    connectionstyle="arc3,rad=-0.35",
    ax=axes[1],
    width=2
)

# parallel C-E
nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("C", "E")],
    connectionstyle="arc3,rad=0.3",
    ax=axes[1],
    width=2
)

nx.draw_networkx_edges(
    G2,
    pos2,
    edgelist=[("C", "E")],
    connectionstyle="arc3,rad=-0.3",
    ax=axes[1],
    width=2
)

axes[1].set_title("Graph 2")

axes[1].axis("off")

plt.tight_layout()

plt.show()


# =====================================================
# BUILD ADJACENCY LIST
# =====================================================

def build_adj_with_edges(G):

    adj = {
        node: []
        for node in G.nodes()
    }

    edge_id = 0

    for u, v in G.edges():

        adj[u].append((v, edge_id))
        adj[v].append((u, edge_id))

        edge_id += 1

    return adj


# =====================================================
# DFS
# =====================================================

def dfs_count(adj, start, visited):

    visited.add(start)

    count = 1

    for v, eid in adj[start]:

        if v not in visited:
            count += dfs_count(adj, v, visited)

    return count


# =====================================================
# VALID EDGE CHECK
# =====================================================

def is_valid_edge(adj, u, v, eid):

    if len(adj[u]) == 1:
        return True

    visited = set()

    count1 = dfs_count(adj, u, visited)

    # remove edge temporarily
    adj[u].remove((v, eid))
    adj[v].remove((u, eid))

    visited = set()

    count2 = dfs_count(adj, u, visited)

    # add edge back
    adj[u].append((v, eid))
    adj[v].append((u, eid))

    return count1 == count2


# =====================================================
# CHECK EULERIAN
# =====================================================

def has_eulerian_circuit(adj):

    for node in adj:

        if len(adj[node]) % 2 != 0:
            return False

    return True


# =====================================================
# FLEURY STEPS
# =====================================================

def fleury_steps(adj):

    adj_copy = {
        u: list(v)
        for u, v in adj.items()
    }

    start = next(
        node
        for node in adj_copy
        if len(adj_copy[node]) > 0
    )

    curr = start

    steps = []

    while any(adj_copy.values()):

        for v, eid in adj_copy[curr]:

            if is_valid_edge(adj_copy, curr, v, eid):

                steps.append((curr, v))

                adj_copy[curr].remove((v, eid))
                adj_copy[v].remove((curr, eid))

                curr = v

                break

    return steps


# =====================================================
# DRAW FLEURY STEPS
# =====================================================
# =====================================================
# DRAW FLEURY STEPS
# =====================================================

# =====================================================
# DRAW FLEURY STEPS
# =====================================================

def draw_fleury_steps(G, pos, v_labels, steps, title):

    cols = 2
    rows = (len(steps) + cols - 1) // cols

    # BIGGER FIGURE
    fig, axes = plt.subplots(
        rows,
        cols,
        figsize=(18, 7 * rows)
    )

    # =====================================================
    # FLATTEN AXES
    # =====================================================

    if rows == 1 and cols == 1:

        axes = [axes]

    elif rows == 1:

        axes = list(axes)

    else:

        axes = [ax for row in axes for ax in row]

    traversed_edges = []

    # =====================================================
    # FIXED LIMITS
    # =====================================================

    x_values = [p[0] for p in pos.values()]
    y_values = [p[1] for p in pos.values()]

    x_min = min(x_values) - 1.5
    x_max = max(x_values) + 1.5

    y_min = min(y_values) - 1.5
    y_max = max(y_values) + 1.5

    # =====================================================
    # DRAW EACH STEP
    # =====================================================

    for i, (u, v) in enumerate(steps):

        traversed_edges.append((u, v))

        ax = axes[i]

        # =================================================
        # DRAW FADED BASE GRAPH FIRST
        # =================================================

        if not isinstance(G, nx.MultiGraph):

            nx.draw_networkx_edges(
                G,
                pos,
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

        else:

            normal_edges = [
                ("A", "C"),
                ("B", "C"),
                ("A", "D"),
                ("B", "F"),
                ("C", "D"),
                ("C", "F"),
                ("D", "F"),
                ("D", "E"),
                ("E", "F")
            ]

            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=normal_edges,
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

            # faded A-B
            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=[("A", "B")],
                connectionstyle="arc3,rad=0.25",
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=[("A", "B")],
                connectionstyle="arc3,rad=-0.25",
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

            # faded C-E
            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=[("C", "E")],
                connectionstyle="arc3,rad=0.20",
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=[("C", "E")],
                connectionstyle="arc3,rad=-0.20",
                width=1.2,
                alpha=0.15,
                edge_color="gray",
                ax=ax
            )

        # =================================================
        # DRAW HIGHLIGHTED TRAVERSED EDGES
        # =================================================

        if not isinstance(G, nx.MultiGraph):

            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=traversed_edges,
                width=3,
                edge_color="black",
                ax=ax
            )

        else:

            ab_count = 0
            ce_count = 0

            for a, b in traversed_edges:

                # A-B curved edges
                if (a == "A" and b == "B") or (a == "B" and b == "A"):

                    rad = 0.25 if ab_count % 2 == 0 else -0.25

                    nx.draw_networkx_edges(
                        G,
                        pos,
                        edgelist=[(a, b)],
                        connectionstyle=f"arc3,rad={rad}",
                        width=3,
                        edge_color="black",
                        ax=ax
                    )

                    ab_count += 1

                # C-E curved edges
                elif (a == "C" and b == "E") or (a == "E" and b == "C"):

                    rad = 0.20 if ce_count % 2 == 0 else -0.20

                    nx.draw_networkx_edges(
                        G,
                        pos,
                        edgelist=[(a, b)],
                        connectionstyle=f"arc3,rad={rad}",
                        width=3,
                        edge_color="black",
                        ax=ax
                    )

                    ce_count += 1

                else:

                    nx.draw_networkx_edges(
                        G,
                        pos,
                        edgelist=[(a, b)],
                        width=3,
                        edge_color="black",
                        ax=ax
                    )

        # =================================================
        # DRAW NODES LAST
        # (prevents edges overlapping nodes)
        # =================================================

        nx.draw_networkx_nodes(
            G,
            pos,
            node_size=520,
            node_color="white",
            edgecolors="black",
            linewidths=2,
            ax=ax
        )

        nx.draw_networkx_labels(
            G,
            pos,
            labels=v_labels,
            font_size=10,
            font_weight="bold",
            ax=ax
        )

        # =================================================
        # TITLE
        # =================================================

        ax.set_title(
            f"Step {i+1}: {v_labels[u]} → {v_labels[v]}",
            fontsize=13,
            fontweight="bold",
            pad=15
        )

        ax.set_xlim(x_min, x_max)
        ax.set_ylim(y_min, y_max)

        ax.set_aspect("equal")

        ax.axis("off")

    # =====================================================
    # HIDE EXTRA AXES
    # =====================================================

    for j in range(i + 1, len(axes)):

        axes[j].axis("off")

    fig.suptitle(
        title,
        fontsize=20,
        fontweight="bold"
    )

    # MUCH CLEANER SPACING
    plt.subplots_adjust(
        left=0.04,
        right=0.96,
        top=0.94,
        bottom=0.04,
        wspace=0.28,
        hspace=0.42
    )

    plt.show()
# GRAPH 1 FLEURY
# =====================================================

adj1 = build_adj_with_edges(G1)

if has_eulerian_circuit(adj1):

    steps1 = fleury_steps(adj1)

    draw_fleury_steps(
        G1,
        pos1,
        v_labels1,
        steps1,
        "Graph 1 - Fleury Algorithm Steps"
    )

else:

    print("Graph 1 has no Eulerian Circuit")


# =====================================================
# GRAPH 2 FLEURY
# =====================================================

adj2 = build_adj_with_edges(G2)

if has_eulerian_circuit(adj2):

    steps2 = fleury_steps(adj2)

    draw_fleury_steps(
        G2,
        pos2,
        v_labels2,
        steps2,
        "Graph 2 - Fleury Algorithm Steps"
    )

else:

    print("Graph 2 has no Eulerian Circuit")