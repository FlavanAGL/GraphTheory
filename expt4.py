import networkx as nx
import matplotlib.pyplot as plt

# Hardcoded degree sequence as requested
degree_sequence = [5, 4, 4, 3, 2, 2, 1, 1]

G = nx.havel_hakimi_graph(degree_sequence)

pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color='red', node_size=1000)

plt.title("Graph Generated from Degree Sequence")
plt.show()