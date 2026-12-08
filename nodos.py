# nodos.py
# Definicion de nodos propios para las estructuras de datos del sistema de cine.
# Un nodo es la unidad fundamental de memoria dinamica: guarda un dato y referencias.


class NodoSimple:
    """Nodo para lista simplemente enlazada, cola y pila.

    Atributos:
        dato: informacion almacenada en el nodo.
        siguiente: referencia al siguiente nodo (None si es el ultimo).
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    """Nodo para lista doblemente enlazada.

    Atributos:
        dato: informacion almacenada en el nodo.
        siguiente: referencia al siguiente nodo (None si es el ultimo).
        anterior: referencia al nodo anterior (None si es el primero).
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None
