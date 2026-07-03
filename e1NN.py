import networkx as nx
import matplotlib.pyplot as plt

g1 = nx.Graph()
g1.add_nodes_from([0,1,2,3,4])

g2 = nx.Graph()
g2.add_nodes_from(range(6))
for i in range(6):
    for j in range(i+1,6):
        g2.add_edge(i,j)

g3 = nx.Graph()
g3.add_nodes_from(range(5))
g3.add_edges_from([(0,1),(1,2),(2,3),(3,4)])

g4 = nx.Graph()
left = [0,1,2]
right = [3,4,5,6]
g4.add_nodes_from(left + right)

for u in left:
    for v in right:
        g4.add_edge(u,v)

g5 = nx.Graph()
g5.add_nodes_from(range(8))
edges_cycle = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,0)]
g5.add_edges_from(edges_cycle)

g6 = nx.Graph()
g6.add_nodes_from(range(6))
g6.add_edges_from([(1,2),(2,3),(3,4),(4,5),(5,1)])
g6.add_edges_from([(0,1),(0,2),(0,3),(0,4),(0,5)])

pos1 = nx.spring_layout(g1)
pos2 = nx.spring_layout(g2)
pos3 = {0:(0,0),1:(1,0),2:(2,0),3:(3,0),4:(4,0)}
pos4 = nx.bipartite_layout(g4, nodes=left)
pos5 = nx.circular_layout(g5)
pos6 = nx.spring_layout(g6)

plt.figure(figsize=(12,8))

plt.subplot(231)
nx.draw(g1,pos1,with_labels=True,node_color='cyan',edge_color='gray')
plt.title("Null Graph N5")

plt.subplot(232)
nx.draw(g2,pos2,with_labels=True,node_color='red',edge_color='gray')
plt.title("Complete Graph K6")

plt.subplot(233)
nx.draw(g3,pos3,with_labels=True,node_color='lightblue',edge_color='gray')
plt.title("Path Graph P5")

plt.subplot(234)
nx.draw(g4,pos4,with_labels=True,node_color='lightgreen',edge_color='gray')
plt.title("Bipartite Graph K3,4")

plt.subplot(235)
nx.draw(g5,pos5,with_labels=True,node_color='lightgray',edge_color='gray')
plt.title("Cycle Graph C8")

plt.subplot(236)
nx.draw(g6,pos6,with_labels=True,node_color='yellow',edge_color='gray')
plt.title("Wheel Graph W6")

plt.tight_layout()
plt.show()