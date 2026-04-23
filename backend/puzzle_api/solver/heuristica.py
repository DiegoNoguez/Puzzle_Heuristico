from .arbol import Nodo

def mejora(nodo_padre, nodo_hijo):
    calidad_padre = 0
    calidad_hijo = 0
    dato_padre = nodo_padre.get_datos()
    dato_hijo = nodo_hijo.get_datos()

    for n in range(1, len(dato_padre)):
        if dato_padre[n] > dato_padre[n-1]:
            calidad_padre += 1
        if dato_hijo[n] > dato_hijo[n-1]:
            calidad_hijo += 1

    return calidad_hijo >= calidad_padre


def buscar_solucion_heuristica(nodo_inicial, solucion, visitados):
    visitados.append(nodo_inicial.get_datos())

    if nodo_inicial.get_datos() == solucion:
        return nodo_inicial

    dato_nodo = nodo_inicial.get_datos()

    hijo_izq = Nodo([dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]])
    hijo_centro = Nodo([dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]])
    hijo_der = Nodo([dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]])

    nodo_inicial.set_hijos([hijo_izq, hijo_centro, hijo_der])

    for hijo in nodo_inicial.get_hijos():
        if hijo.get_datos() not in visitados and mejora(nodo_inicial, hijo):
            sol = buscar_solucion_heuristica(hijo, solucion, visitados)
            if sol:
                return sol

    return None


def resolver(estado_inicial, solucion):
    visitados = []
    nodo_inicial = Nodo(estado_inicial)

    nodo = buscar_solucion_heuristica(nodo_inicial, solucion, visitados)

    if nodo is None:
        return []

    resultado = []
    while nodo.get_padre() is not None:
        resultado.append(nodo.get_datos())
        nodo = nodo.get_padre()

    resultado.append(estado_inicial)
    resultado.reverse()

    return resultado