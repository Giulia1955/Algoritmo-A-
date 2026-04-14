import networkx as nx
from scapy.all import traceroute, conf
from collections import defaultdict
import socket

def obter_ip_local():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        meu_ip = s.getsockname()[0]
        s.close()
        return meu_ip
    except Exception:
        return "Minha_Maquina"

ip_origem = obter_ip_local()

network = nx.DiGraph()
alvos = ["8.8.8.8", "1.1.1.1", "208.67.222.222"]

data, unans = traceroute(alvos, maxttl=15, timeout=2, verbose=False)

rotas = defaultdict(list)

for snd, rcv in data:
    ttl = snd.ttl
    ip_roteador = rcv.src
    destino_final = snd.dst
    
    rtt_ms = (rcv.time - snd.time) * 1000 
    
    rotas[destino_final].append((ttl, ip_roteador, rtt_ms))

for destino, saltos in rotas.items():
    saltos.sort(key=lambda x: x[0])
    no_anterior = ip_origem
    
    for ttl, ip_atual, rtt_atual in saltos:
        network.add_edge(no_anterior, ip_atual, weight=rtt_atual)
        no_anterior = ip_atual

for origem, alvo, atributos in network.edges(data=True):
    print(f"{origem} -> {alvo} | Tempo Total (RTT): {atributos['weight']:.2f} ms")

print(f"\nTotal de Vértices (Nós) descobertos: {network.number_of_nodes()}")
print(f"Total de Arestas (Conexões) criadas: {network.number_of_edges()}")
