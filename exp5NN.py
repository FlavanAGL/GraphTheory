import networkx as nx
import matplotlib.pyplot as plt

# Input adjacency matrix
n = int(input("Enter number of vertices: "))
print("Enter adjacency matrix:")

adj_matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    adj_matrix.append(row)

# Create graph from adjacency matrix
G = nx.Graph()

for i in range(n):
    for j in range(i, n):
        if adj_matrix[i][j] == 1:
            G.add_edge(i, j)

# Generate Line Graph
L = nx.line_graph(G)

# Draw original graph
plt.figure(figsize=(6, 3))
plt.subplot(121)
nx.draw(G, with_labels=True, node_color='lightblue')
plt.title("Original Graph")

# Draw line graph
plt.subplot(122)
nx.draw(L, with_labels=True, node_color='lightgreen')
plt.title("Line Graph")

plt.show()