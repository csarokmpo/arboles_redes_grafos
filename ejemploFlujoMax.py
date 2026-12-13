from math import inf

def max_flow(capacity, source, sink):
    n=len(capacity)
    F = [[0]*n for _ in range(n)] #iniciar flujo F en 0

    i=0 #iteraciones

    while True:
        i += 1
        #print("\n" + "="*50)
        #print(f"ITERACIÓN {i}")
        #print("="*50)

        #quitar etiquetas
        predecessor = [None]*n
        val = [None]*n

        #etiquetar la fuente
        predecessor[source] = -1
        val[source] = inf

        U = [source]  # nodos etiquetados no examinados

        #print(f"Inicial: U = {U}")
        #print(f"val = {val}")
        #print(f"pred = {predecessor}")

        # 3. Buscar camino aumentante
        while val[sink] is None:
            if len(U) == 0:
                #print("\nNo hay más nodos en U → flujo máximo alcanzado")
                #return sum(F[source]), F
                return F

            v = U.pop(0)
            #print(f"\nExplorando nodo {v}, Δ = {val[v]}")
            
            # --- Aristas hacia adelante ---
            for w in range(n):
                if val[w] is None and F[v][w] < capacity[v][w]:
                    predecessor[w] = v
                    val[w] = min(val[v], capacity[v][w] - F[v][w])
                    U.append(w)

                    #print(f"  Forward: {v}->{w}")
                    #print(f"    capacidad residual = {capacity[v][w] - F[v][w]}")
                    #print(f"    val[{w}] = {val[w]}")

            # --- Aristas hacia atrás ---
            for w in range(n):
                if val[w] is None and F[w][v] > 0:
                    predecessor[w] = v
                    val[w] = min(val[v], F[w][v])
                    U.append(w)

                    #print(f"  Backward: {v}<-{w}")
                    #print(f"    flujo disponible = {F[w][v]}")
                    #print(f"    val[{w}] = {val[w]}")

            #print(f"U ahora = {U}")

        # 4. Encontramos camino aumentante
        #print("\nSe encontró camino aumentante")

        delta = val[sink]
        print(f"Δ (flujo a aumentar) = {delta}")

        # Reconstruir camino
        path = []
        v = sink
        while v != source:
            path.append(v)
            v = predecessor[v]
        path.append(source)
        path.reverse()

        print(f"Camino: {path}")

        # 5. Actualizar flujo
        v = sink
        while v != source:
            u = predecessor[v]

            if capacity[u][v] > 0:
                print(f"  Aumentando flujo {u}->{v} en {delta}")
                F[u][v] += delta
            else:
                print(f"  Disminuyendo flujo {v}->{u} en {delta}")
                F[v][u] -= delta

            v = u

        print("\nMatriz de flujo actual:")
        for row in F:
            print(row)

# Grafo de 4 nodos
capacity = [
    [0, 3, 2, 0],  # 0
    [0, 0, 1, 2],  # 1
    [0, 0, 0, 3],  # 2
    [0, 0, 0, 0]   # 3
]

source = 0
sink = 3


print("Flujo máximo:", max_flow(capacity, source, sink))