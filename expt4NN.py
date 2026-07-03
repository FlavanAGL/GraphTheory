import networkx as nx
import matplotlib.pyplot as plt
import math

degree_sequence = [5, 4, 4, 3, 2, 2, 1, 1]
n = len(degree_sequence)

G = nx.Graph()
G.add_nodes_from(range(n))

deg_list = [(degree_sequence[i], i) for i in range(n)]

graphs = []
titles = []

step = 1

while True:
    # Sort degrees in descending order
    deg_list.sort(key=lambda x: (-x[0], x[1]))
    print(f"\nStep {step}: {deg_list}")

    d, v = deg_list[0]

    if d == 0:
        print("Graph construction complete.")
        break

    deg_list = deg_list[1:]

    if d > len(deg_list):
        print("Invalid degree sequence")
        exit()

    edges_added = []

    # Connect to next d nodes
    for i in range(d):
        deg, u = deg_list[i]

        if deg - 1 < 0:
            print("Invalid degree sequence")
            exit()

        G.add_edge(v, u)
        edges_added.append(f"{v}-{u}")

        deg_list[i] = (deg - 1, u)

    # Save graph snapshot (ONE per iteration)
    graphs.append(G.copy())
    titles.append(f"Step {step}: {v} → {', '.join(edges_added)}")

    step += 1


# 🔷 Plot all steps on one page
num_steps = len(graphs)
cols = 3
rows = math.ceil(num_steps / cols)

fig, axes = plt.subplots(rows, cols, figsize=(16, 6 * rows))
axes = axes.flatten()

for i in range(num_steps):
    # closer node placement
    pos = nx.circular_layout(graphs[i])

    nx.draw(graphs[i], pos,
            ax=axes[i],
            with_labels=True,
            node_color='lightgreen',
            node_size=500,
            font_size=12,
            width=2)

    axes[i].set_title(titles[i])

# Hide extra empty plots
for i in range(num_steps, len(axes)):
    axes[i].axis('off')

# spacing adjustments
plt.tight_layout(pad=3.0)
plt.subplots_adjust(hspace=0.6, wspace=0.4, top=0.9)

plt.suptitle("Step-by-Step Graph Construction (Havel-Hakimi)", fontsize=16)

plt.show()