import collections
import math

def bfs_distancia(grid_size, obstaculos, inicio, fin):
    filas, columnas = grid_size
    if inicio == fin:
        return 0
    
    cola = collections.deque([[inicio, 0]])
    visitados = {inicio}
    
    while cola:
        actual, dist = cola.popleft()
        r, c = actual
        
        for dr, dc in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < filas and 0 <= nc < columnas and (nr, nc) not in obstaculos:
                if (nr, nc) == fin:
                    return dist + 1
                if (nr, nc) not in visitados:
                    visitados.add((nr, nc))
                    cola.append([(nr, nc), dist + 1])
    
    return float("inf")

def precomputar_distancias(grid_size, obstaculos, puntos):
    num_puntos = len(puntos)
    matriz = [[float("inf")] * num_puntos for _ in range(num_puntos)]
    for i in range(num_puntos):
        matriz[i][i] = 0
        for j in range(i + 1, num_puntos):
            d = bfs_distancia(grid_size, obstaculos, puntos[i], puntos[j])
            matriz[i][j] = d
            matriz[j][i] = d
    return matriz

def algoritmo_dp_nucleo(k, dist_matriz):

    dp = [[float("inf")] * k for _ in range(1 << k)]
    
    for i in range(k):
        dp[1 << i][i] = dist_matriz[0][i + 1]
    
    for mask in range(1, 1 << k):
        for j in range(k):
            if (mask >> j) & 1:
                mask_previa = mask ^ (1 << j)
                if mask_previa == 0:
                    continue
                for i in range(k):
                    if (mask_previa >> i) & 1:
                        nuevo_costo = dp[mask_previa][i] + dist_matriz[i + 1][j + 1]
                        if nuevo_costo < dp[mask][j]:
                            dp[mask][j] = nuevo_costo
                            
    l_optimo = float("inf")
    mask_completa = (1 << k) - 1
    for i in range(k):
        costo_final = dp[mask_completa][i] + dist_matriz[i + 1][k + 1]
        if costo_final < l_optimo:
            l_optimo = costo_final
            
    return l_optimo

def algoritmo_greedy_nucleo(k, dist_matriz):
    actual_idx = 0 
    visitados = set()
    l_greedy = 0
    
    while len(visitados) < k:
        mejor_punto = -1
        minima_distancia = float("inf")
        
        for i in range(k):
            cp_idx = i + 1
            if cp_idx not in visitados:
                d = dist_matriz[actual_idx][cp_idx]
                if d < minima_distancia:
                    minima_distancia = d
                    mejor_punto = cp_idx
        
        visitados.add(mejor_punto)
        l_greedy += minima_distancia
        actual_idx = mejor_punto
        
    l_greedy += dist_matriz[actual_idx][k + 1]
    return l_greedy

def solucion_dp(grid_size, obstaculos, inicio, fin, checkpoints):
    puntos = [inicio] + checkpoints + [fin]
    dist_matriz = precomputar_distancias(grid_size, obstaculos, puntos)
    return algoritmo_dp_nucleo(len(checkpoints), dist_matriz)

def solucion_greedy(grid_size, obstaculos, inicio, fin, checkpoints):
    puntos = [inicio] + checkpoints + [fin]
    dist_matriz = precomputar_distancias(grid_size, obstaculos, puntos)
    return algoritmo_greedy_nucleo(len(checkpoints), dist_matriz)
