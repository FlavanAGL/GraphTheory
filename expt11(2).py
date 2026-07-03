import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.path import Path
import matplotlib.patches as patches

G = nx.Graph()

nodes = ['A', 'B', 'C', 'F', 'E', 'D', 'G', 'H', 'I']
G.add_nodes_from(nodes)

pos = {'A': (0, 2), 'B': (1, 2), 'C': (2, 2),
       'F': (0, 1), 'E': (1, 1), 'D': (2, 1),
       'G': (0, 0), 'H': (1, 0), 'I': (2, 0)}

grid_edges = [('A','B'), ('B','C'),
              ('F','E'), ('E','D'),
              ('G','H'), ('H','I'),
              ('A','F'), ('F','G'),
              ('B','E'), ('E','H'),
              ('C','D'), ('D','I'),
              ('A','I')]

G.add_edges_from(grid_edges)

coloring = {}

for node in G.nodes():

    used_colors = set()

    for neighbor in G.neighbors(node):

        if neighbor in coloring:
            used_colors.add(coloring[neighbor])

    color = 0

    while color in used_colors:
        color += 1

    coloring[node] = color

print("\nVertex Coloring:\n")

for node in sorted(coloring):
    print(f"{node} --> Color {coloring[node]}")

colors = ["red", "green", "skyblue", "yellow"]

node_colors = [colors[coloring[node]] for node in G.nodes()]

fig, ax = plt.subplots(figsize=(7,7))

nx.draw_networkx_nodes(G, pos, node_size=1400, node_color=node_colors,
                       edgecolors='black', linewidths=2, ax=ax)

nx.draw_networkx_labels(G, pos, font_size=14,
                        font_weight='bold', ax=ax)

normal_edges = [e for e in grid_edges if e != ('A', 'I')]

nx.draw_networkx_edges(G, pos, edgelist=normal_edges,
                       width=2, ax=ax)

verts = [(0, 2.1), (0, 2.5), (2.5, 2.5),
         (2.5, 0), (2.1, 0)]

codes = [Path.MOVETO, Path.LINETO,
         Path.LINETO, Path.LINETO, Path.LINETO]

path = Path(verts, codes)

patch = patches.PathPatch(path, facecolor='none',
                          lw=2, edgecolor='black',
                          capstyle='round')

ax.add_patch(patch)

chromatic_number = max(coloring.values()) + 1

plt.title(f"Manual Vertex Coloring\nChromatic Number = {chromatic_number}",
          fontsize=14)

plt.xlim(-0.5, 3.0)
plt.ylim(-0.5, 3.0)

plt.axis('off')
plt.tight_layout()
plt.show()