import networkx as nx
import matplotlib.pyplot as plt
from itertools import permutations

G1 = nx.Graph()
edges1 = [
    (1,2),(1,3),(1,5),
    (2,3),(2,4),(3,4),(2,5)
]
G1.add_edges_from(edges1)

G2 = nx.Graph()
edges2 = [
    ("B","A"),("B","D"),("B","E"),
    ("C","A"),("C","E"),("D","A"),("A","E")
]
G2.add_edges_from(edges2)

pos_G1 = {
    1:(0,3),
    2:(0,2),
    3:(0.563,2.193),
    4:(0,1),
    5:(1.604,1.644)
}

pos_G2 = {
    "B":(0,3),
    "A":(4.234,2.271),
    "C":(1.868,2.415),
    "D":(2.452,1.598),
    "E":(2,0.8)
}

plt.subplot(1,2,1)
nx.draw(G1,pos_G1,with_labels=True,node_size=2000,node_color="lightgreen")
plt.title("Graph G1")

plt.subplot(1,2,2)
nx.draw(G2,pos_G2,with_labels=True,node_size=2000,node_color="lightcoral")
plt.title("Graph G2")


def graph_properties(G, edges, name):
    print("\nProperties of", name)

    vertices = set()
    for u,v in edges:
        vertices.add(u)
        vertices.add(v)

    print("Number of vertices:", len(vertices))
    print("Number of edges:", len(edges))

    print("Degrees of vertices:")
    for v in vertices:
        degree = 0
        for u,w in edges:
            if v==u or v==w:
                degree += 1
        print("Node",v,"Degree",degree)

    # cycles using networkx (same as your first code)
    cycles = nx.cycle_basis(G)
    print("Number of cycles:", len(cycles))
    print("Cycles and their lengths:")
    for i,cycle in enumerate(cycles,1):
        print("Cycle",i,": Nodes",cycle,", Length",len(cycle))


def find_mapping(edges1, edges2):
    v1 = list(set([x for e in edges1 for x in e]))
    v2 = list(set([x for e in edges2 for x in e]))

    for perm in permutations(v2):
        mapping = dict(zip(v1, perm))
        mapped_edges = [(mapping[u], mapping[v]) for u,v in edges1]

        mapped_edges_set = set([tuple(sorted(e)) for e in mapped_edges])
        edges2_set = set([tuple(sorted(e)) for e in edges2])

        if mapped_edges_set == edges2_set:
            return mapping

    return None


def check_isomorphic(edges1, edges2):
    v1 = set()
    v2 = set()

    for u,v in edges1:
        v1.add(u)
        v1.add(v)

    for u,v in edges2:
        v2.add(u)
        v2.add(v)

    if len(edges1) != len(edges2) or len(v1) != len(v2):
        return False

    def degree_list(vertices, edges):
        deg=[]
        for v in vertices:
            d=0
            for u,w in edges:
                if v==u or v==w:
                    d+=1
            deg.append(d)
        deg.sort()
        return deg

    return degree_list(v1,edges1) == degree_list(v2,edges2)


graph_properties(G1,edges1,"G1")
graph_properties(G2,edges2,"G2")


if check_isomorphic(edges1,edges2):
    print("\nGraphs are Isomorphic")

    mapping = find_mapping(edges1, edges2)

    if mapping:
        print("Bijection Mapping :")
        for k,v in mapping.items():
            print(k," -> ",v)
else:
    print("\nGraphs are NOT Isomorphic")


plt.show()