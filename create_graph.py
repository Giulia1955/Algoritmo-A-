import networkx as nx
from scapy.all import traceroute, conf
from collections import defaultdict
import socket
import pydot
from graphviz import Source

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
alvos = [
    "1.1.1.1", "1.0.0.1", "76.76.2.0", "76.76.10.0", "185.222.222.222", 
    "45.11.45.11", "8.8.8.8", "8.8.4.4", "194.242.2.2", "5.1.66.255", 
    "185.150.99.255", "81.3.27.54", "95.217.11.63", "135.181.103.31", 
    "80.67.169.12", "80.67.169.40", "45.80.1.6", "75.75.75.75", 
    "75.75.76.76", "64.6.64.6", "64.6.65.6", "76.76.2.11", "76.76.10.11", 
    "91.239.100.100", "208.67.222.222", "208.67.220.220", "146.255.56.98", 
    "199.58.83.33", "185.95.218.42", "185.95.218.43", "5.9.164.112", 
    "89.233.43.71", "86.54.11.100", "86.54.11.200", "86.54.11.1", "86.54.11.201", "86.54.11.13", "86.54.11.213", "86.54.11.12", 
    "86.54.11.212", "86.54.11.11", "86.54.11.211", "89.234.186.112", 
    "158.64.1.29", "185.246.188.51", "185.49.141.37", "185.247.225.17", 
    "95.215.19.53", "8.8.8.8", "1.1.1.1", "208.67.222.222"
]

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
