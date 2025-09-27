


# ------------------------------------------Algoritmo de Dijkstra---------------------------------
import heapq
from collections import deque

def dijkstra(grafo, inicio):
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0
    cola_prioridad = [(0, inicio)]

    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)

        if distancia_actual > distancias[nodo_actual]:
            continue

        for vecino, peso in grafo[nodo_actual].items():
            distancia = distancia_actual + peso
            
            if distancia < distancias[vecino]:
                distancias[vecino] = distancia
                heapq.heappush(cola_prioridad, (distancia, vecino))
    return distancias

grafo_dijkstra = {
    'A': {'B': 2, 'C': 5},
    'B': {'A': 2, 'C': 6, 'D': 1},
    'C': {'A': 5, 'B': 6, 'D': 2, 'E': 5},
    'D': {'B': 1, 'C': 2, 'E': 1},
    'E': {'C': 5, 'D': 1}
}
resultado_dijkstra = dijkstra(grafo_dijkstra, 'A')
print("Distancias mínimas desde A (Dijkstra):")
for nodo, distancia in resultado_dijkstra.items():
    print(f"A → {nodo}: {distancia}")

# ----------------------------------Algoritmo de Floyd-Warshall-----------------------------------

def floyd_warshall(grafo):
    nodos = list(grafo.keys())
    n = len(nodos)
    
    dist = [[float('inf')] * n for _ in range(n)]
    
    for i in range(n):
        dist[i][i] = 0
        
    for u in grafo:
        for v, peso in grafo[u].items():
            dist[nodos.index(u)][nodos.index(v)] = peso
            
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    print("\nMatriz de distancias mínimas (Floyd-Warshall):")
    print("  ", end="")
    for nodo in nodos:
        print(f"{nodo:4}", end="")
    print()
    

    for i, fila in enumerate(dist):
        print(f"{nodos[i]}:", end="")
        for valor in fila:
            if valor == float('inf'):
                print(" inf", end="")
            else:
                print(f"{valor:4}", end="")
        print()

grafo_floyd = {
    'A': {'B': 3, 'C': 8},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {'A': 2}
}
floyd_warshall(grafo_floyd)

# ----------------------------------Búsqueda en Anchura (BFS)-----------------------------------

def bfs(grafo, inicio, meta):
    visitados = set()
    cola = deque([[inicio]]) 
    
    while cola:
        camino = cola.popleft()
        nodo = camino[-1]
        
        if nodo == meta:
            return camino
        
        if nodo not in visitados:
            for vecino in grafo[nodo]:
                nuevo_camino = list(camino)
                nuevo_camino.append(vecino)
                cola.append(nuevo_camino)
            
            visitados.add(nodo)
            
    return None

grafo_bfs = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print("\nCamino BFS de A a F:", bfs(grafo_bfs, 'A', 'F'))
