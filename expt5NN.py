import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    (1,2,10),(1,3,9),(1,4,6),(1,5,12),
    (2,5,8),
    (3,4,7),(3,6,5),
    (4,5,8),(4,6,8),(4,7,7),
    (5,7,4),(5,9,13),
    (6,7,14),(6,8,6),
    (7,8,8),(7,9,8),
    (8,9,10)
]


G.add_weighted_edges_from(edges)

pos = {
    1:(3,8), 2:(7,8),
    3:(1,6), 4:(4,6), 5:(8,6),
    6:(1,3), 7:(5,4),
    8:(3,1), 9:(7,1)
}

plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
nx.draw(G, pos, with_labels=True, node_size=800, node_color="lightblue",edgecolors="black", linewidths=1)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Original Graph")

L = nx.Graph()

edge_nodes = list(G.edges())

for i in range(len(edge_nodes)):
    for j in range(i+1, len(edge_nodes)):
        e1 = edge_nodes[i]
        e2 = edge_nodes[j]

        if len(set(e1) & set(e2)) > 0:
            L.add_edge(e1, e2)

plt.subplot(1,2,2)
nx.draw(L, with_labels=True, node_size=1000, node_color="lightblue",edgecolors="black")
plt.title("Line Graph ")
plt.show()