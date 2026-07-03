import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    ('w','v','a'), ('u','v','b'), ('u','w','c'),
    ('w','x','d'), ('y','x','e'), ('x','z','f'),
    ('r','t','g'), ('t','s','h'), ('r','s','i'),
    ('v','z','j'), ('z','t','k'), ('v','y','l'),
    ('x','r','m'), ('y','z','n'), ('w','y','o'),
    ('z','r','p')
]

G.add_weighted_edges_from(edges)

pos = {
    'u':(0,5), 'w':(2,7), 'v':(2,3),
    'x':(6,7), 'y':(4,5), 'z':(6,3),
    'r':(8,5), 's':(11,5), 't':(9,3)
}

# ---- Line graph ----
L = nx.line_graph(G)

# map edges → labels
edge_label_map = {}
for u, v, data in G.edges(data=True):
    edge_label_map[(u, v)] = data['weight']
    edge_label_map[(v, u)] = data['weight']

L = nx.relabel_nodes(L, edge_label_map)

pos_L = {
    'a':(1,8), 'b':(0,6), 'c':(2,6),
    'd':(3,8), 'e':(4,6), 'f':(5,8),
    'g':(8,8), 'h':(10,6), 'i':(9,6),
    'j':(3,4), 'k':(6,4), 'l':(2,4),
    'm':(7,6), 'n':(5,2), 'o':(3,2), 'p':(7,2)
}

plt.figure(figsize=(14,6))

# Original graph
plt.subplot(1,2,1)
nx.draw(G, pos, with_labels=True,
        node_size=800, node_color="lightblue",
        edgecolors="black")

labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.title("Original Graph")

# Line graph (NO OVERLAP)
plt.subplot(1,2,2)

nx.draw(L, pos_L,
        with_labels=True,
        node_size=900,
        node_color="lightgreen",
        edgecolors="black",
        font_size=10)

plt.title("Line Graph (Clean Layout)")

plt.tight_layout()
plt.show()