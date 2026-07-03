import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    (1,2,10),
    (1,3,9),
    (1,4,6),
    (1,5,12),
    (2,5,8),
    (3,4,7),
    (3,6,5),
    (4,5,8),
    (4,6,8),
    (4,7,7),
    (5,7,4),
    (5,9,13),
    (6,7,14),
    (6,8,6),
    (7,8,8),
    (7,9,8),
    (8,9,10)
]

G.add_weighted_edges_from(edges)

pos = {
    1: (0, 2),
    2: (2, 2),
    3: (-1, 1),
    4: (0, 1),
    5: (2, 1),
    6: (-1, 0),
    7: (1, 0),
    8: (0, -1),
    9: (2, -1)
}

source = 1
target = 9

path = nx.dijkstra_path(G, source, target)
distance = nx.dijkstra_path_length(G, source, target)

plt.figure(figsize=(12,6))

plt.subplot(1,2,1)
nx.draw(G, pos, with_labels=True, node_size=800)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Original Graph")

plt.subplot(1,2,2)

nx.draw(G, pos, with_labels=True, node_size=800, alpha=0.3)

path_edges = list(zip(path, path[1:]))

nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='red')
nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3, edge_color='red')

nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.title(f"Shortest Path\n{path} | Cost = {distance}")

plt.tight_layout()
plt.show()