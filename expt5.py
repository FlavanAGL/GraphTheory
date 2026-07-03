import matplotlib.pyplot as plt

# Input adjacency matrix
n = int(input("Enter number of vertices: "))
print("Enter adjacency matrix:")

adj = []
for i in range(n):
    adj.append(list(map(int, input().split())))

# Step 1: List all edges
edges = []
for i in range(n):
    for j in range(i, n):
        if adj[i][j] == 1:
            edges.append((i, j))

print("Edges of original graph:", edges)

# Step 2: Each edge becomes a vertex in line graph
line_vertices = list(range(len(edges)))

# Step 3: Create adjacency matrix for line graph
L_adj = [[0]*len(edges) for _ in range(len(edges))]

# Step 4 & 5: Check shared endpoints
for i in range(len(edges)):
    for j in range(i+1, len(edges)):
        e1 = edges[i]
        e2 = edges[j]

        # Check if edges share a common vertex
        if (e1[0] in e2) or (e1[1] in e2):
            L_adj[i][j] = 1
            L_adj[j][i] = 1

# Output line graph adjacency matrix
print("\nLine Graph Adjacency Matrix:")
for row in L_adj:
    print(*row)

# Optional: simple visualization
def draw_graph(adj_matrix, title):
    n = len(adj_matrix)
    for i in range(n):
        for j in range(i+1, n):
            if adj_matrix[i][j] == 1:
                plt.plot([i, j], [i, j])

    plt.title(title)

plt.figure(figsize=(8,4))

plt.subplot(121)
draw_graph(adj, "Original Graph")

plt.subplot(122)
draw_graph(L_adj, "Line Graph")

plt.show()