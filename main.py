import networkx as nx
network_simulation = nx.Graph()
network_simulation.add_edge('A', 'B', weight=1)
network_simulation.add_edge('B', 'C', weight=2)
network_simulation.add_edge('A', 'C', weight=3)
network_simulation.add_edge('C', 'D', weight=1)
network_simulation.add_edge('B', 'D', weight=4)
print("Edges in the network simulation:")
for edge in network_simulation.edges(data=True):
    print(edge)

f=[] #vetor de indices abertos
g=[] #vetor de indices fechados
pai=[] #vetor de pais
g=network_simulation.nodes()
