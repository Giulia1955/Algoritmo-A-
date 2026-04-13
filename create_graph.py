import networkx as nx
from scapy.all import traceroute

alvos = ["8.8.8.8", "google.com"]
data, unans = traceroute(alvos, maxttl=20, verbose=False)

print(data)


'''
network = nx.DiGraph()

network.add_edge("192.168.1.5", "192.168.1.1", weight=2.5)   # PC para Roteador Local
network.add_edge("192.168.1.1", "200.15.10.1", weight=12.0)  # Roteador Local para ISP
network.add_edge("200.15.10.1", "104.20.22.5", weight=35.8)  # ISP para Destino

network.add_edge("104.20.22.5", "200.15.10.1", weight=32.1)
network.add_edge("200.15.10.1", "192.168.1.1", weight=14.5)
network.add_edge("192.168.1.1", "192.168.1.5", weight=1.1)

network.add_edge("192.168.1.1", "189.10.50.1", weight=20.0)  # Rota por outro ISP
network.add_edge("189.10.50.1", "104.20.22.5", weight=15.0)  # ISP alternativo para Destino

print("--- Teste de Acesso aos Dados ---")
print(f"Nós alcançáveis a partir de 192.168.1.1: {list(network.successors('192.168.1.1'))}")
#Nós alcançáveis a partir de 192.168.1.1: ['200.15.10.1', '192.168.1.5', '189.10.50.1']

tempo_ida = network['192.168.1.1']['200.15.10.1']['weight']
print(f"Tempo do Roteador para o ISP 1: {tempo_ida} ms")
#Tempo do Roteador para o ISP 1: 12.0 ms
'''
