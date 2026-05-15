import json
import random
import os
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def configurar_mapa(grid_size, num_obstaculos, num_checkpoints):
    filas, columnas = grid_size
    celdas = [(r, c) for r in range(filas) for c in range(columnas)]
    random.shuffle(celdas)
    
    inicio = celdas[0]
    fin = celdas[1]
    checkpoints = celdas[2:2 + num_checkpoints]
    obstaculos = celdas[2 + num_checkpoints:2 + num_checkpoints + num_obstaculos]
    
    return {
        "grid": [filas, columnas],
        "inicio": inicio,
        "fin": fin,
        "checkpoints": checkpoints,
        "obstaculos": obstaculos
    }

def dibujar_mapa(config, id_prueba, carpeta_salida):
    filas, columnas = config["grid"]
    # Matriz para colores: 0=blanco, 1=negro, 2=verde, 3=rojo, 4=azul
    matriz = [[0 for _ in range(columnas)] for _ in range(filas)]
    
    for r, c in config["obstaculos"]:
        matriz[r][c] = 1
        
    r_ini, c_ini = config["inicio"]
    matriz[r_ini][c_ini] = 2
    
    r_fin, c_fin = config["fin"]
    matriz[r_fin][c_fin] = 3
    
    for r, c in config["checkpoints"]:
        matriz[r][c] = 4
        
    cmap = ListedColormap(["white", "black", "green", "red", "blue"])
    
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.matshow(matriz, cmap=cmap)
    
    ax.set_xticks(range(columnas))
    ax.set_yticks(range(filas))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.grid(which="both", color="gray", linestyle="-", linewidth=0.5)
    
    plt.title(f"Prueba {id_prueba} - Checkpoints: {len(config['checkpoints'])}")
    
    ruta_imagen = os.path.join(carpeta_salida, f"mapa_prueba_{id_prueba}.png")
    plt.savefig(ruta_imagen, bbox_inches="tight")
    plt.close()

def generar_entradas():
    # Semilla fija para asegurar la reproducibilidad
    random.seed(42)
    
    carpeta_mapas = "mapas_pruebas"
    if not os.path.exists(carpeta_mapas):
        os.makedirs(carpeta_mapas)
    
    parametros = [
        {"grid": (15, 15), "obs": 30, "cp": 2},
        {"grid": (15, 15), "obs": 30, "cp": 4},
        {"grid": (15, 15), "obs": 30, "cp": 6},
        {"grid": (15, 15), "obs": 30, "cp": 8},
        {"grid": (15, 15), "obs": 30, "cp": 10},
        {"grid": (15, 15), "obs": 30, "cp": 12},
        {"grid": (15, 15), "obs": 30, "cp": 14},
        {"grid": (15, 15), "obs": 30, "cp": 16},
        {"grid": (15, 15), "obs": 30, "cp": 18},
        {"grid": (15, 15), "obs": 30, "cp": 20},
        {"grid": (15, 15), "obs": 30, "cp": 22},
    ]
    
    entradas_generadas = []
    
    for i, p in enumerate(parametros):
        config = configurar_mapa(p["grid"], p["obs"], p["cp"])
        config["id"] = i + 1
        entradas_generadas.append(config)
        dibujar_mapa(config, i + 1, carpeta_mapas)
        print(f"Generado mapa {i + 1} con {p['cp']} checkpoints.")
        
    with open("entradas_prueba.json", "w") as f:
        json.dump(entradas_generadas, f, indent=4)
        
    print("Todas las entradas han sido guardadas en entradas_prueba.json")

if __name__ == "__main__":
    generar_entradas()
