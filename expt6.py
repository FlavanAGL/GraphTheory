import networkx as nx
import matplotlib.pyplot as plt
import math

G = nx.Graph()

edges = [
    (1, 2, 6), (1, 3, 7),
    (2, 3, 8), (2, 4, 9), (2, 6, 14),
    (3, 4, 5), (3, 5, 4),
    (4, 5, 6), (4, 6, 10),
    (5, 7, 7),
    (6, 7, 11), (6, 8, 8),
    (7, 8, 6)
]

G.add_weighted_edges_from(edges)

pos = {
    1: (0, 2),
    2: (2, 3),
    3: (2, 1),
    4: (4, 2),
    5: (4, 0),
    6: (6, 3),
    7: (6, 1),
    8: (8, 2)
}

plt.figure()
nx.draw(G, pos, with_labels=True, node_color='lightcoral', node_size=1000,edgecolors="black")
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Original Graph")
plt.gca().set_aspect('equal')
plt.show()

parent = {}
rank = {}

def find(u):
    if parent[u] != u:
        parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    ru, rv = find(u), find(v)
    if ru == rv:
        return False
    if rank[ru] > rank[rv]:
        parent[rv] = ru
    elif rank[ru] < rank[rv]:
        parent[ru] = rv
    else:
        parent[rv] = ru
        rank[ru] += 1
    return True

for node in G.nodes():
    parent[node] = node
    rank[node] = 0

edges_sorted = sorted(edges, key=lambda x: x[2])

mst = nx.Graph()
mst.add_nodes_from(G.nodes())

steps = []
selected_edges = []
total_cost = 0

for u, v, w in edges_sorted:
    if union(u, v):
        mst.add_edge(u, v, weight=w)
        total_cost += w
        selected_edges.append((u, v))
        steps.append(list(selected_edges))

cols = 3
rows = math.ceil(len(steps) / cols)

fig, axes = plt.subplots(rows, cols, figsize=(10, rows * 3))
axes = axes.flatten()

for i, step_edges in enumerate(steps):
    temp = nx.Graph()
    temp.add_nodes_from(G.nodes())
    temp.add_edges_from(step_edges)

    ax = axes[i]

    # draw nodes
    nx.draw_networkx_nodes(temp, pos, node_color='lightblue', node_size=400,edgecolors="black", ax=ax)
    nx.draw_networkx_labels(temp, pos, font_size=8, ax=ax)

    # draw previous edges (black)
    prev_edges = step_edges[:-1]
    nx.draw_networkx_edges(temp, pos, edgelist=prev_edges, width=1.5, edge_color='black', ax=ax)

    # draw current edge (highlighted)
    curr_edge = [step_edges[-1]]
    nx.draw_networkx_edges(temp, pos, edgelist=curr_edge, width=3, edge_color='red', ax=ax)

    # edge labels
    edge_labels = {(u,v):G[u][v]['weight'] for u,v in step_edges}
    nx.draw_networkx_edge_labels(temp, pos, edge_labels=edge_labels, font_size=7, ax=ax)

    ax.set_title(f"Step {i+1}", fontsize=10)
    ax.set_aspect('equal')
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 4)
    ax.axis('off')

for j in range(i + 1, len(axes)):
    axes[j].axis('off')

plt.subplots_adjust(
    left=0.05,
    right=0.95,
    top=0.92,
    bottom=0.05,
    wspace=0.25,
    hspace=0.35
)

plt.show()

print("Total MST Cost =", total_cost)