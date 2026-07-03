import networkx as nx
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2,2,figsize=(10,8))

G = nx.Graph()
edges = [
    (1,2),(2,3),(3,4),(4,5),(5,1),
    (6,7),(7,8),(8,9),(9,10),(10,6),
    (1,6),(2,7),(3,8),(4,9),(5,10)
]
G.add_edges_from(edges)

pos = {
    1:(0,3),2:(2.8,1),3:(1.7,-2.5),4:(-1.7,-2.5),5:(-2.8,1),
    6:(0,1.5),7:(1.5,0.5),8:(1,-1.5),9:(-1,-1.5),10:(-1.5,0.6)
}

nx.draw(G,pos,ax=axes[0,0],node_color='red',with_labels=True)
axes[0,0].set_title("Original Graph")

V = [1,2,3,6,7,8]
IG = nx.Graph()

IG.add_nodes_from(V)

for u,v in edges:
    if u in V and v in V:
        IG.add_edge(u,v)

nx.draw(IG,pos,ax=axes[1,0],node_color='yellow',with_labels=True)
axes[1,0].set_title("Induced Subgraph")

E = [(1,2),(2,3),(1,6),(2,7)]
EIG = nx.Graph()

for u,v in E:
    EIG.add_edge(u,v)

nx.draw(EIG,pos,ax=axes[1,1],node_color='lightblue',with_labels=True)
axes[1,1].set_title("Edge Induced Subgraph")

ST = nx.Graph()

for i in range(1,11):
    ST.add_node(i)

span_edges = [
    (1,2),(2,3),(3,4),(4,5),
    (5,6),(6,7),(7,8),(8,9),(9,10)
]

ST.add_edges_from(span_edges)

nx.draw(ST,pos,ax=axes[0,1],node_color='lightgray',with_labels=True)
axes[0,1].set_title("Spanning Graph")

plt.show()