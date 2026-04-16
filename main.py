import networkx as nx
import heapq
import socket
from scapy.all import traceroute
from collections import defaultdict
import pickle


def imprimir_arestas(G):
    print("\n--- Conexões do Grafo (Arestas) ---")
    for origem, destino, dados in G.edges(data=True):
        peso = dados.get('weight', 0)
        print(f"Origem: {origem:15} -> Destino: {destino:15} | RTT: {peso:.2f} ms")
    print("-----------------------------------\n")

def obter_ip_local():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        meu_ip = s.getsockname()[0]
        s.close()
        return meu_ip
    except Exception:
        return "127.0.0.1"

def obter_grafo():
    network = nx.DiGraph()
    ip_origem = obter_ip_local()
    
    alvos = ["8.8.8.8", "1.1.1.1", "8.8.4.4", "208.67.222.222"]

    print(f"Iniciando traceroute de {ip_origem}...")
    data, unans = traceroute(alvos, maxttl=20, timeout=2, verbose=False)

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
            network.add_edge(no_anterior, ip_atual, weight=max(0.1, rtt_atual))
            no_anterior = ip_atual

    with open('network_data.pkl', 'wb') as f:
        pickle.dump(network, f)

    return network


def heuristica_simples(u, t, G):
    try:
        return nx.shortest_path_length(G, source=u, target=t)
    except:
        return 0

def a_estrela(G, s, t):
    if s not in G or t not in G:
        return None, float('inf')

    # g[v]: custo real do início até v
    g = {node: float('inf') for node in G.nodes()}
    g[s] = 0
    
    # Fila de prioridade: (f_score, node)
    # f = g + h
    pq = [(heuristica_simples(s, t, G), s)]
    pai = {s: None}
    fechados = set()

    while pq:
        f_atual, v = heapq.heappop(pq)

        if v == t:
            caminho = []
            while v is not None:
                caminho.append(v)
                v = pai[v]
            return caminho[::-1], g[t]

        if v in fechados:
            continue
        fechados.add(v)

        for u in G.neighbors(v):
            custo_aresta = G[v][u].get('weight', 1)
            tentativa_g = g[v] + custo_aresta
            
            if tentativa_g < g[u]:
                g[u] = tentativa_g
                pai[u] = v
                f_u = tentativa_g + heuristica_simples(u, t, G)
                heapq.heappush(pq, (f_u, u))
                
    return None, float('inf')

if __name__ == "__main__":
    network = obter_grafo()

    imprimir_arestas(network)

    origem = obter_ip_local()
    destino = "200.25.51.24"

    print(f"\nGrafo gerado: {network.number_of_nodes()} nós e {network.number_of_edges()} arestas.")

    if destino in network:
        caminho_result, custo_total = a_estrela(network, origem, destino)
        if caminho_result:
            print(f"\nCaminho A* encontrado:")
            print(f" -> ".join(caminho_result))
            print(f"Tempo total (RTT acumulado): {custo_total:.2f} ms")
        else:
            print(f"\nNão foi possível encontrar uma rota para {destino}")
    else:
        print(f"\nO destino {destino} não foi alcançado pelo traceroute e não está no grafo.")
