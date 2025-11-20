import time
import random

def busqueda_lineal(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def busqueda_binaria(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def benchmark(algoritmo, arr, target, iteraciones=10):
    tiempos = []
    for _ in range(iteraciones):
        inicio = time.perf_counter()
        algoritmo(arr, target)
        fin = time.perf_counter()
        tiempos.append(fin - inicio)
    return sum(tiempos) / len(tiempos)

# Ejecutar benchmarks
tamanos = [100, 1000, 10000, 100000, 1000000]
for n in tamanos:
    arr = list(range(n))
    target = random.randint(0, n-1)
    
    tiempo_lineal = benchmark(busqueda_lineal, arr, target)
    tiempo_binaria = benchmark(busqueda_binaria, arr, target)
    
    print(f"n={n}: Lineal={tiempo_lineal:.6f}s, Binaria={tiempo_binaria:.6f}s")
