import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
G.add_edges_from([
    (1,2),(2,3),(3,4),(4,5),(5,1),
    (6,7),(7,8),(8,9),(9,10),(10,6),
    (1,6),(2,7),(3,8),(4,9),(5,10)
])

pos = {
    1:(0,3), 2:(2.8,1), 3:(1.7,-2.5), 4:(-1.7,-2.5), 5:(-2.8,1),
    6:(0,1.5), 7:(1.5,0.5), 8:(1,-1.5), 9:(-1,-1.5), 10:(-1.5,0.6)
}

print("1. Induced Subgraph (Vertex)")
print("2. Edge Induced Subgraph")
print("3. Spanning Subgraph")
choice = int(input("Enter choice: "))

if choice == 1:
    vertices = list(map(int, input("Enter vertices separated by space: ").split()))
    H = G.subgraph(vertices)
    nx.draw(H, pos, with_labels=True, node_color='lightgreen')
    plt.title("Induced Subgraph")

elif choice == 2:
    n = int(input("How many edges? "))
    edges = []
    for i in range(n):
        u, v = map(int, input("Enter edge (u v): ").split())
        edges.append((u, v))
    H = G.edge_subgraph(edges)
    nx.draw(H, pos, with_labels=True, node_color='lightcoral')
    plt.title("Edge Induced Subgraph")

elif choice == 3:
    n = int(input("How many edges for spanning graph? "))
    SG = nx.Graph()
    SG.add_nodes_from(G.nodes())
    for i in range(n):
        u, v = map(int, input("Enter edge (u v): ").split())
        SG.add_edge(u, v)
    nx.draw(SG, pos, with_labels=True, node_color='yellow')
    plt.title("Spanning Subgraph")

else:
    print("Invalid choice")

plt.show()
