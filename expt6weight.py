import networkx as nx
import matplotlib.pyplot as plt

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

nx.draw(G, pos, with_labels=True, node_color='red', node_size=1000)

labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.show()