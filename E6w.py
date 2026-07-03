import networkx as nx
import matplotlib.pyplot as plt

matrix = [
    [0, 34, 32, 40, 17, 41],
    [34, 0, 3, 19, 11, 44],
    [32, 3, 0, 42, 4, 27],
    [40, 19, 42, 0, 30, 26],
    [17, 11, 4, 30, 0, 16],
    [41, 44, 27, 26, 16, 0]
]

V = len(matrix)

G = nx.Graph()

for i in range(V):
    for j in range(i + 1, V):
        if matrix[i][j] != 0:
            G.add_edge(i, j, weight=matrix[i][j])

pos = nx.circular_layout(G)

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1000)

labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.title("Weighted Graph")
plt.show()