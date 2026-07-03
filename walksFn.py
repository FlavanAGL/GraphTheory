import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.path import Path
import matplotlib.patches as patches

# =====================================================
# CREATE GRAPH
# =====================================================

G = nx.Graph()

nodes = ['A', 'B', 'C',
         'F', 'E', 'D',
         'G', 'H', 'I']

G.add_nodes_from(nodes)

# =====================================================
# NODE POSITIONS
# =====================================================

pos = {
    'A': (0, 2), 'B': (1, 2), 'C': (2, 2),
    'F': (0, 1), 'E': (1, 1), 'D': (2, 1),
    'G': (0, 0), 'H': (1, 0), 'I': (2, 0)
}

# =====================================================
# EDGES
# =====================================================

grid_edges = [
    ('A','B'), ('B','C'),

    ('F','E'), ('E','D'),

    ('G','H'), ('H','I'),

    ('A','F'), ('F','G'),

    ('B','E'), ('E','H'),

    ('C','D'), ('D','I'),

    # Extra edge
    ('A','I')
]

G.add_edges_from(grid_edges)

coloring = nx.coloring.greedy_color(
    G,
    strategy='saturation_largest_first'
)

print("\nVertex Coloring:\n")

for node in sorted(coloring):
    print(f"{node} --> Color {coloring[node]}")

# =====================================================
# COLOR MAP
# =====================================================

colors = [
    "red",
    "green",
    "blue",
]

node_colors = [
    colors[coloring[node]]
    for node in G.nodes()
]

# =====================================================
# CREATE FIGURE
# =====================================================

fig, ax = plt.subplots(figsize=(7,7))

# =====================================================
# DRAW NODES
# =====================================================

nx.draw_networkx_nodes(
    G,
    pos,
    node_size=1400,
    node_color=node_colors,
    edgecolors='black',
    linewidths=2,
    ax=ax
)

# =====================================================
# DRAW LABELS
# =====================================================

nx.draw_networkx_labels(
    G,
    pos,
    font_size=14,
    font_weight='bold',
    ax=ax
)

# =====================================================
# DRAW NORMAL EDGES
# =====================================================

normal_edges = [
    e for e in grid_edges
    if e != ('A', 'I')
]

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=normal_edges,
    width=2,
    ax=ax
)

# =====================================================
# MANUAL OUTER EDGE (A TO I)
# =====================================================

verts = [
    (0, 2.1),     # Start above A
    (0, 2.5),     # Top-left
    (2.5, 2.5),   # Top-right
    (2.5, 0),     # Bottom-right
    (2.1, 0)      # End near I
]

codes = [
    Path.MOVETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO,
    Path.LINETO
]

path = Path(verts, codes)

patch = patches.PathPatch(
    path,
    facecolor='none',
    lw=2,
    edgecolor='black',
    capstyle='round'
)

ax.add_patch(patch)

# =====================================================
# TITLE
# =====================================================

chromatic_number = max(coloring.values()) + 1

plt.title(
    f"Vertex Coloring Using Greedy Algorithm\nChromatic Number = {chromatic_number}",
    fontsize=14
)

# =====================================================
# FINAL DISPLAY
# =====================================================

plt.xlim(-0.5, 3.0)
plt.ylim(-0.5, 3.0)

plt.axis('off')
plt.tight_layout()
plt.show()