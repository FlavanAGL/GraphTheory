import matplotlib.pyplot as plt
import heapq
import networkx as nx 

# -------- GRAPH --------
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

# -------- ADJ LIST --------
graph = {}
for u, v, w in edges:
    graph.setdefault(u, []).append((v, w))
    graph.setdefault(v, []).append((u, w)) 

# -------- DIJKSTRA TABLE --------
def dijkstra_table(graph, source):
    pq = [(0, source)]
    dist = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}
    visited = set()

    dist[source] = 0

    step = 0
    nodes = sorted(graph.keys())

    print("\nDijkstra Table:\n")
    print("Step | Uᵢ\t\t| " + " | ".join(str(n) for n in nodes))
    print("-"*90)

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        # Print row
        row = []
        for n in nodes:
            if dist[n] == float('inf'):
                row.append("∞")
            elif parent[n] is None:
                row.append(f"{dist[n]}")
            else:
                row.append(f"{dist[n]}({parent[n]})")

        print(f"{step:<4} | {str(visited):<15} | " + " | ".join(row))

        # Relaxation
        for v, weight in graph[u]:
            if v not in visited and dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

        step += 1


# -------- DIJKSTRA PATH --------
def dijkstra(graph, source, target):
    pq = [(0, source)]  
    dist = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}

    dist[source] = 0

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u == target:
            break

        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    # Path reconstruction
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()

    return path, dist[target]


# -------- RUN --------
source = 1
target = 9

# PRINT TABLE
dijkstra_table(graph, source)

# FIND PATH
path, distance = dijkstra(graph, source, target)

print("\nShortest Path:", path)
print("Total Cost:", distance)

# -------- DRAW GRAPH --------
G = nx.Graph()
G.add_weighted_edges_from(edges)

pos = {
    1: (0, 2), 2: (2, 2),
    3: (-1, 1), 4: (0, 1), 5: (2, 1),
    6: (-1, 0), 7: (1, 0),
    8: (0, -1), 9: (2, -1)
}

plt.figure(figsize=(12,6))

# Original Graph
plt.subplot(1,2,1)
nx.draw(G, pos, with_labels=True, node_size=800)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Original Graph")

# Shortest Path Graph
plt.subplot(1,2,2)
nx.draw(G, pos, with_labels=True, node_size=800, alpha=0.3)

path_edges = list(zip(path, path[1:]))

nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='red')
nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3, edge_color='red')

nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.title(f"Shortest Path\n{path} | Cost = {distance}")

plt.tight_layout()
plt.show()