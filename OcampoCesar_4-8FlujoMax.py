# Universidad Autónoma del Estado de Morelos
# Centro de Investigación en Ciencias
# Licenciatura en Inteligencia Artificial
# Redes, árboles y grafos: examen parcial 2
# Profesor: Dr. Dan Sidney Díaz Guerrero
# Código: Algoritmo de flujo máximo
# Alumno: César Mauricio Ocampo Ramírez
# Mayo 2026

import numpy as np
from math import inf

def max_flow(capacity, source, sink):

    n = len(capacity)

    F = [[0]*n for _ in range(n)] #inicializar flujo en cero

    iteration = 0 #para contar y mostrar el número de iteración
    
    while True: #ciclo principal del algoritmo
        iteration += 1
        print(f"\nIteración {iteration}:")

        predecessor = [None]*n #quitar etiquetas
        val = [None]*n
        
        direction = [None]*n #indicar orientación de aristas (propias u impropias)

        predecessor[source] = -1 #etiquetar fuente con -1
        val[source] = inf
        
        U = [source] #lista de vértices etiquetados sin explroar

        while val[sink] is None: #ciclo para buscar camino aumentante

            if len(U) == 0: #si queda vacío U, terminar el ciclo y devolver Fmax
                maxflow = sum(F[source][j] for j in range(n))
                return maxflow

            v = U.pop(0) #quitar primer vértce
            delta = val[v] #valor de delta, valor del vértice v actual

            for w in range(n): #vertices hacia adelante
                if val[w] is None: #si vw propiamente orientada
                    if F[v][w] < capacity[v][w]: #compara flujo vw con capacidad vw
                        predecessor[w] = v #asigna v como predecesor de w
                        val[w] = min( #asigna valor a w
                            delta,
                            capacity[v][w] - F[v][w]
                        )

                        direction[w] = "forward" #etiqueta vw como arista propiamente orientada
                        U.append(w)

            for w in range(n): #vertices hacia atras
                if val[w] is None:
                    if F[w][v] > 0:
                        predecessor[w] = v
                        val[w] = min(
                            delta,
                            F[w][v]
                        )

                        direction[w] = "backward" #etiqueta vw como arista impropiamente orientada

                        U.append(w)

        path = [] #reconstruye camino P
        w = sink
        while w != source:
            path.append(w)
            w = predecessor[w]
        path.append(source)
        path.reverse() #revertir para mostrarlo de fuente a sumidero
        print("Camino P =", path_to_letters(path))
        
        delta = val[sink] #valor de delta = val(z)
        print("Δ =", delta) #mostrar valor de delta

        v = sink

        while v != source:
            u = predecessor[v] #asignar predecesor de v a u
            if direction[v] == "forward": 
                F[u][v] += delta #añadir delta a aristas propiamente orientadas
            else:
                F[v][u] -= delta #restar delta a aristas impropiamente orientadas
            v = u #mover v a u
        current_flow = sum(F[source][j] for j in range(n)) #sumar valor de delta al flujo F

        print(f"Valor actual del flujo |F| = {current_flow}")


# MATRIZ DE CAPACIDADES EJERCICIO 4
C4 = np.array([
    [0,10, 0, 0, 0,11, 0, 0, 0, 9, 0, 0, 0, 0, 0],  # a
    [0, 0, 6, 0, 0, 0,12, 0, 0, 0, 0, 0, 0, 0, 0],  # b
    [0, 0, 0, 8, 0, 0, 0, 7, 0, 0, 0, 0, 0, 0, 0],  # c
    [0, 0, 0, 0,10, 0, 0, 0,10, 0, 0, 0, 0, 0, 0],  # d
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,10],  # e
    [0, 8, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0],  # f
    [0, 0, 6, 0, 0, 0, 0,12, 0, 0, 7, 0, 0, 0, 0],  # g
    [0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 8, 6, 0],  # h
    [0, 0, 0, 0,14, 0, 0, 0, 0, 0, 0, 0, 0, 0,10],  # i
    [0, 0, 0, 0, 0, 8, 2, 0, 0, 0, 4, 0, 0, 0, 0],  # j
    [0, 0, 0, 0, 0, 0, 0,12, 0, 0, 0,10, 0, 0, 0],  # k
    [0, 0, 0, 0, 0, 0, 0, 9, 0, 0, 0, 0, 8, 0, 0],  # l
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0],  # m
    [0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0,12],  # n
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]   # z
])

def path_to_letters(path): #diccionario de numeros a letras para visualizar caminos P

    labels = {
        0:"a", 1:"b", 2:"c", 3:"d", 4:"e",
        5:"f", 6:"g", 7:"h", 8:"i", 9:"j",
        10:"k", 11:"l", 12:"m", 13:"n", 14:"z"
    }

    return [labels[v] for v in path]

print("\nEjercicio 4\n")

resultado4 = max_flow(C4, 0, 14) #llama a la función para el ejercicio 4
print("Flujo máximo (ejercicio 4) =", resultado4)

print("\n---------------------------\n") 

C8 = np.array([
    [0, 5, 0, 6, 0, 0, 6, 0, 0], # a
    [0, 0, 3, 5, 6, 0, 0, 0, 0], # b
    [0, 0, 0, 0, 0, 2, 0, 0,10], # c
    [0, 0, 0, 0,10, 0, 4, 0, 0], # d
    [0, 0, 0, 0, 0, 6, 0, 6, 0], # e
    [0, 0, 0, 0, 0, 0, 0, 5, 4], # f
    [0, 0, 0, 0, 4, 0, 0, 0, 0], # g
    [0, 0, 0, 0, 0, 0, 0, 0, 8], # h
    [0, 0, 0, 0, 0, 0, 0, 0, 0]  # z
])

print("Ejercicio 8\n")
resultado8 = max_flow(C8, 0, 8)
print("Flujo máximo (ejercicio 8) =", resultado8,"\n") #llama a la función para el ejercicio 8

print("\n---------------------------\n")
print("Comprobación: invertir arista en corte\n")

C8alt = np.array([ #matriz de capacidades para el ejercicio 8 con arista (e,f) invertida (arista en corte mínimo)
    [0, 5, 0, 6, 0, 0, 6, 0, 0], # a
    [0, 0, 3, 5, 6, 0, 0, 0, 0], # b
    [0, 0, 0, 0, 0, 2, 0, 0,10], # c
    [0, 0, 0, 0,10, 0, 4, 0, 0], # d
    [0, 0, 0, 0, 0, 0, 0, 6, 0], # e
    [0, 0, 0, 0, 6, 0, 0, 5, 4], # f
    [0, 0, 0, 0, 4, 0, 0, 0, 0], # g
    [0, 0, 0, 0, 0, 0, 0, 0, 8], # h
    [0, 0, 0, 0, 0, 0, 0, 0, 0]  # z
])

resultado8alt = max_flow(C8alt, 0, 8)
print("\nFlujo máximo (ejercicio 8 arista ef inversa) =", resultado8alt,"\n") #llama a la función para el ejercicio 8 con arista (e,f) invertida