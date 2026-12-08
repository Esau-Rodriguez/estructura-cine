# ordenamiento.py
# Implementacion de algoritmos de ordenamiento propios sobre nodos (sin .sort(),
# sorted(), [], .append(), .pop(), collections.deque ni queue.Queue).
# Dos algoritmos distintos: Bubble Sort y Quick Sort.
# Criterios de comparacion: id (folio), categoria (prioridad) y total (monto).

from estructuras import ListaSimple


def obtener_valor(boleto, criterio):
    """Obtiene el campo de comparacion de un boleto segun el criterio."""
    if criterio == "id":
        return boleto.id_boleto
    elif criterio == "categoria":
        return boleto.categoria  # 1 = VIP, 2 = Preferente, 3 = General
    elif criterio == "total":
        return boleto.total
    else:
        raise ValueError("Criterio no valido. Use: id, categoria o total.")


# =========================================================
# ALGORITMO 1: BUBBLE SORT (BURBUJA) SOBRE NODOS
# =========================================================
def burbuja(lista_simple, criterio="id", ascendente=True):
    """Ordena una copia de la lista usando Bubble Sort intercalando datos de nodos.
    Devuelve una nueva ListaSimple ordenada sin modificar la original.
    """
    copia = lista_simple.clonar()
    if copia.cabeza is None or copia.cabeza.siguiente is None:
        return copia

    swapped = True
    while swapped:
        swapped = False
        actual = copia.cabeza
        while actual.siguiente is not None:
            val1 = obtener_valor(actual.dato, criterio)
            val2 = obtener_valor(actual.siguiente.dato, criterio)

            if (ascendente and val1 > val2) or (not ascendente and val1 < val2):
                # Intercambiar los datos (no los nodos)
                aux = actual.dato
                actual.dato = actual.siguiente.dato
                actual.siguiente.dato = aux
                swapped = True

            actual = actual.siguiente

    return copia


# =========================================================
# ALGORITMO 2: QUICK SORT SOBRE NODOS
# =========================================================
def _particionar(lista_simple, criterio, ascendente):
    """Separa la lista (menos el pivote) en dos ListasSimple: menores y mayores."""
    if lista_simple.cabeza is None:
        return None, None, None

    pivote = lista_simple.cabeza.dato
    val_pivote = obtener_valor(pivote, criterio)

    menores = ListaSimple()
    mayores = ListaSimple()

    actual = lista_simple.cabeza.siguiente
    while actual is not None:
        val_actual = obtener_valor(actual.dato, criterio)
        if ascendente:
            if val_actual <= val_pivote:
                menores.insertar_final(actual.dato)
            else:
                mayores.insertar_final(actual.dato)
        else:
            if val_actual >= val_pivote:
                menores.insertar_final(actual.dato)
            else:
                mayores.insertar_final(actual.dato)
        actual = actual.siguiente

    return pivote, menores, mayores


def _unir(izquierda, pivote, derecha):
    """Une izquierda + pivote + derecha en una nueva ListaSimple."""
    resultado = ListaSimple()

    actual = izquierda.cabeza if izquierda is not None else None
    while actual is not None:
        resultado.insertar_final(actual.dato)
        actual = actual.siguiente

    resultado.insertar_final(pivote)

    actual = derecha.cabeza if derecha is not None else None
    while actual is not None:
        resultado.insertar_final(actual.dato)
        actual = actual.siguiente

    return resultado


def quick_sort(lista_simple, criterio="id", ascendente=True):
    """Ordena una copia de la lista usando Quick Sort recursivo sobre nodos.
    Devuelve una nueva ListaSimple ordenada sin modificar la original.
    """
    if lista_simple.cabeza is None or lista_simple.cabeza.siguiente is None:
        return lista_simple.clonar()

    pivote, menores, mayores = _particionar(lista_simple, criterio, ascendente)

    izq_ordenada = quick_sort(menores, criterio, ascendente)
    der_ordenada = quick_sort(mayores, criterio, ascendente)

    return _unir(izq_ordenada, pivote, der_ordenada)


# Alias por claridad en el menu de reportes
bubble_sort = burbuja
quickSort = quick_sort
