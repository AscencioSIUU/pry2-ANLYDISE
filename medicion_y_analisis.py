import json
import time
import numpy as np
import matplotlib.pyplot as plt
import soluciones

def cargar_entradas(archivo_json):
    with open(archivo_json, "r") as f:
        return json.load(f)

def realizar_mediciones(entradas):
    resultados = {
        "checkpoints": [],
        "tiempos_dp": [],
        "tiempos_greedy": [],
        "distancia_dp": [],
        "distancia_greedy": []
    }
    
    print("Iniciando medicion de tiempos y distancias...")
    for prueba in entradas:
        num_cp = len(prueba["checkpoints"])
        grid_size = prueba["grid"]
        obstaculos = set(tuple(o) for o in prueba["obstaculos"])
        inicio = tuple(prueba["inicio"])
        fin = tuple(prueba["fin"])
        checkpoints = [tuple(cp) for cp in prueba["checkpoints"]]
        
        puntos = [inicio] + checkpoints + [fin]
        dist_matriz = soluciones.precomputar_distancias(grid_size, obstaculos, puntos)
        
        print(f"Procesando prueba con {num_cp} checkpoints...")
        
        # Medicion DP
        start = time.perf_counter()
        dist_dp = soluciones.algoritmo_dp_nucleo(num_cp, dist_matriz)
        end = time.perf_counter()
        tiempo_dp = end - start
        
        # Medicion Greedy
        start = time.perf_counter()
        dist_greedy = soluciones.algoritmo_greedy_nucleo(num_cp, dist_matriz)
        end = time.perf_counter()
        tiempo_greedy = end - start
        
        resultados["checkpoints"].append(num_cp)
        resultados["tiempos_dp"].append(tiempo_dp)
        resultados["tiempos_greedy"].append(tiempo_greedy)
        resultados["distancia_dp"].append(dist_dp)
        resultados["distancia_greedy"].append(dist_greedy)
        
    return resultados

def imprimir_tabla_comparativa(resultados):
    print("\nTabla Comparativa de Distancias:")
    print("-" * 50)
    print("k CP | Distancia DP | Distancia Greedy | Diferencia")
    print("-" * 50)
    for i in range(len(resultados["checkpoints"])):
        k = resultados["checkpoints"][i]
        d_dp = resultados["distancia_dp"][i]
        d_gr = resultados["distancia_greedy"][i]
        dif = d_gr - d_dp
        print(f"{k:4d} | {d_dp:12.1f} | {d_gr:16.1f} | {dif:10.1f}")
    print("-" * 50)

def generar_analisis(resultados):
    x = np.array(resultados["checkpoints"])
    y_dp = np.array(resultados["tiempos_dp"])
    y_greedy = np.array(resultados["tiempos_greedy"])
    
    # Regresion para Greedy
    coeffs_greedy = np.polyfit(x, y_greedy, 2)
    poly_greedy = np.poly1d(coeffs_greedy)
    
    # Regresion para DP
    log_y_dp = np.log(y_dp)
    coeffs_dp = np.polyfit(x, log_y_dp, 1)
    def exp_dp(val):
        return np.exp(coeffs_dp[1]) * np.exp(coeffs_dp[0] * val)
    
    x_range = np.linspace(min(x), max(x), 100)
    
    # Grafica solo Greedy
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y_greedy, color="green", label="Datos Greedy")
    plt.plot(x_range, poly_greedy(x_range), "g--", label="Ajuste Cuadratico")
    plt.xlabel("Numero de Checkpoints k")
    plt.ylabel("Tiempo de Ejecucion s")
    plt.title("Analisis de Complejidad Greedy")
    plt.legend()
    plt.grid(True)
    plt.savefig("analisis_greedy.png")
    plt.close()
    
    # Grafica solo DP
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y_dp, color="blue", label="Datos DP")
    plt.plot(x_range, [exp_dp(val) for val in x_range], "b--", label="Ajuste Exponencial")
    plt.xlabel("Numero de Checkpoints k")
    plt.ylabel("Tiempo de Ejecucion s")
    plt.title("Analisis de Complejidad DP")
    plt.legend()
    plt.grid(True)
    plt.savefig("analisis_dp.png")
    plt.close()
    
    # Grafica comparativa
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y_dp, color="blue", label="Datos DP")
    plt.scatter(x, y_greedy, color="green", label="Datos Greedy")
    plt.plot(x_range, [exp_dp(val) for val in x_range], "b--", label="Ajuste DP")
    plt.plot(x_range, poly_greedy(x_range), "g--", label="Ajuste Greedy")
    plt.xlabel("Numero de Checkpoints k")
    plt.ylabel("Tiempo de Ejecucion s")
    plt.title("Comparacion de Tiempos de Ejecucion")
    plt.legend()
    plt.grid(True)
    plt.savefig("analisis_comparativo.png")
    plt.close()
    
    print("Graficas guardadas: analisis_greedy.png, analisis_dp.png, analisis_comparativo.png")
    
    print("\nResultados de las regresiones:")
    print(f"Ecuacion Greedy: {coeffs_greedy[0]:.2e}k^2 + {coeffs_greedy[1]:.2e}k + {coeffs_greedy[2]:.2e}")
    print(f"Ecuacion DP ajuste exponencial: y = {np.exp(coeffs_dp[1]):.2e} * e^{coeffs_dp[0]:.2e} * k")

def generar_imagen_tabla(resultados):
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.axis("off")
    
    columnas = ["k CP", "Distancia DP", "Distancia Greedy", "Diferencia", "Tiempo DP s", "Tiempo Greedy s"]
    datos_tabla = []
    
    for i in range(len(resultados["checkpoints"])):
        k = resultados["checkpoints"][i]
        d_dp = resultados["distancia_dp"][i]
        d_gr = resultados["distancia_greedy"][i]
        dif = d_gr - d_dp
        t_dp = resultados["tiempos_dp"][i]
        t_gr = resultados["tiempos_greedy"][i]
        
        datos_tabla.append([
            f"{k}",
            f"{d_dp:.1f}",
            f"{d_gr:.1f}",
            f"{dif:.1f}",
            f"{t_dp:.6f}",
            f"{t_gr:.6f}"
        ])
    
    tabla = ax.table(
        cellText=datos_tabla,
        colLabels=columnas,
        cellLoc="center",
        loc="center"
    )
    
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(10)
    tabla.scale(1.2, 1.5)
    
    plt.title("Tabla de Resultados Empiricos", pad=20)
    plt.savefig("tabla_resultados.png", bbox_inches="tight", dpi=300)
    plt.close()
    print("Imagen de la tabla guardada como tabla_resultados.png")

if __name__ == "__main__":
    entradas = cargar_entradas("entradas_prueba.json")
    resultados = realizar_mediciones(entradas)
    imprimir_tabla_comparativa(resultados)
    generar_imagen_tabla(resultados)
    generar_analisis(resultados)
