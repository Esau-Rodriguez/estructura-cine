# estructuras.py
# Implementacion de Matriz, ListaSimple, ListaDoble, ListaCircular, Pila y Cola.
# Todo se construye sobre nodos propios (NodoSimple, NodoDoble).
# RESTRICTION: Solo la Matriz usa list de Python (arreglo 2D fijo N x M iniciado en None).
# Las demas estructuras operan mediante referencias de nodos. No se usan [], .append(),
# .pop(), collections.deque ni queue.Queue.

from nodos import NodoSimple, NodoDoble


# =========================================================
# 1. MATRIZ BIDIMENSIONAL (N x M) - Butacas de la sala de cine
# =========================================================
class MatrizButacas:
    """Arreglo 2D de tamaño fijo (filas x columnas) inicializado con None.
    Es el unico espacio donde se permite usar list de Python.
    Distribucion fisica de asientos/salas/camas/cajas/estantes.
    """

    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.capacidad = filas * columnas
        self.ocupadas = 0
        # Matriz 2D fija de tamaño N x M, inicializada con None.
        self.matriz = [[None for _ in range(columnas)] for _ in range(filas)]

    def esta_llena(self):
        return self.ocupadas == self.capacidad

    def esta_vacia(self):
        return self.ocupadas == 0

    def validar_coordenadas(self, fila, columna):
        if fila < 0 or fila >= self.filas or columna < 0 or columna >= self.columnas:
            raise IndexError(
                f"Coordenada fuera de rango. Filas: 1 a {self.filas}, "
                f"Butacas: 1 a {self.columnas}."
            )

    def ocupar_butaca(self, fila, columna, boleto):
        if self.esta_llena():
            raise OverflowError("OVERFLOW: La sala esta llena, no hay butacas disponibles.")
        self.validar_coordenadas(fila, columna)
        if self.matriz[fila][columna] is not None:
            letra = chr(ord("A") + fila)
            raise ValueError(
                f"La butaca Fila {letra} - Asiento {columna + 1} ya esta ocupada."
            )
        self.matriz[fila][columna] = boleto
        self.ocupadas += 1
        return fila, columna

    def ocupar_primera_disponible(self, boleto):
        if self.esta_llena():
            raise OverflowError("OVERFLOW: Todas las butacas de la sala estan ocupadas.")
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] is None:
                    self.matriz[i][j] = boleto
                    self.ocupadas += 1
                    return i, j
        raise OverflowError("OVERFLOW: Todas las butacas de la sala estan ocupadas.")

    def liberar_butaca(self, fila, columna):
        if self.esta_vacia():
            raise IndexError("UNDERFLOW: Todas las butacas de la sala ya estan libres.")
        self.validar_coordenadas(fila, columna)
        if self.matriz[fila][columna] is None:
            letra = chr(ord("A") + fila)
            raise ValueError(
                f"La butaca Fila {letra} - Asiento {columna + 1} ya esta libre."
            )
        boleto = self.matriz[fila][columna]
        self.matriz[fila][columna] = None
        self.ocupadas -= 1
        return boleto

    def obtener_butaca(self, fila, columna):
        self.validar_coordenadas(fila, columna)
        return self.matriz[fila][columna]

    def mostrar(self):
        print("\n--- MAPA DE LA SALA DE CINE (PANTALLA AL FRENTE) ---")
        encabezado = "          "
        for j in range(self.columnas):
            encabezado += f"|  But {j + 1}   "
        print(" " * 12 + "[ ======== PANTALLA ======== ]")
        print(encabezado + "|")
        print("-" * (len(encabezado) + 1))

        for i in range(self.filas):
            letra = chr(ord("A") + i)
            print(f"Fila {letra} ({i + 1}) ", end="")
            for j in range(self.columnas):
                celda = self.matriz[i][j]
                if celda is None:
                    print("| [LIBRE]  ", end="")
                else:
                    print(f"| FOL:{getattr(celda, 'id_boleto', '?'):3d}  ", end="")
            print("|")
        print("-" * (len(encabezado) + 1))
        print(f"Butacas ocupadas: {self.ocupadas} de {self.capacidad}")


# =========================================================
# 2. COLA (FIFO) - Fila de clientes en taquilla
# =========================================================
class Cola:
    """Cola FIFO implementada con nodos simples y referencias frente/final.
    Operaciones: enqueue, dequeue, peek, is_empty.
    """

    def __init__(self, limite=12):
        self.frente = None
        self.final = None
        self.tamano = 0
        self.limite = limite

    def is_empty(self):
        return self.frente is None

    def is_full(self):
        return self.tamano >= self.limite

    def enqueue(self, dato):
        if self.is_full():
            raise OverflowError(
                f"OVERFLOW: La fila de taquilla esta llena (limite {self.limite})."
            )
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError(
                "UNDERFLOW: No hay clientes esperando en la fila de taquilla."
            )
        dato_atendido = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato_atendido

    def peek(self):
        if self.is_empty():
            return None
        return self.frente.dato

    def mostrar(self):
        if self.is_empty():
            print("La fila de taquilla esta vacia.")
            return
        actual = self.frente
        pos = 1
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1


# =========================================================
# 3. PILA (LIFO) - Charola de lentes 3D sanitizados
# =========================================================
class Pila:
    """Pila LIFO implementada con nodos simples y referencia a la cima.
    Operaciones: push, pop, peek, is_empty.
    """

    def __init__(self, limite=12):
        self.cima = None
        self.tamano = 0
        self.limite = limite

    def is_empty(self):
        return self.cima is None

    def is_full(self):
        return self.tamano >= self.limite

    def push(self, dato):
        if self.is_full():
            raise OverflowError(
                f"OVERFLOW: La charola de lentes 3D esta llena (limite {self.limite})."
            )
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cima
        self.cima = nuevo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise IndexError(
                "UNDERFLOW: No quedan lentes 3D disponibles en la charola."
            )
        dato_retirado = self.cima.dato
        self.cima = self.cima.siguiente
        self.tamano -= 1
        return dato_retirado

    def peek(self):
        if self.is_empty():
            return None
        return self.cima.dato

    def mostrar(self):
        if self.is_empty():
            print("La pila de lentes 3D esta vacia.")
            return
        actual = self.cima
        nivel = self.tamano
        while actual is not None:
            if actual is self.cima:
                print(f"  [Nivel {nivel}] {actual.dato}  <-- CIMA")
            else:
                print(f"  [Nivel {nivel}] {actual.dato}")
            actual = actual.siguiente
            nivel -= 1


# =========================================================
# 4. LISTA SIMPLEMENTE ENLAZADA - Bitacora de operaciones finalizadas
# =========================================================
class ListaSimple:
    """Lista simplemente enlazada con insercion al inicio/final, busqueda por clave
    y recorrido lineal. Sirve como bitacora historica de operaciones finalizadas.
    """

    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1

    def buscar_por_clave(self, clave, attr="id_boleto"):
        """Busqueda lineal por clave sobre un atributo del dato."""
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, attr, None) == clave:
                return actual.dato
            actual = actual.siguiente
        return None

    def buscar_por_id(self, folio_buscado):
        return self.buscar_por_clave(folio_buscado, "id_boleto")

    def clonar(self):
        """Crea una copia de nodos para ordenar sin modificar la lista original."""
        copia = ListaSimple()
        actual = self.cabeza
        while actual is not None:
            copia.insertar_final(actual.dato)
            actual = actual.siguiente
        return copia

    def mostrar(self):
        if self.cabeza is None:
            print("La lista simple esta vacia.")
            return
        actual = self.cabeza
        pos = 1
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1


# =========================================================
# 5. LISTA DOBLEMENTE ENLAZADA - Registros activos en sala
# =========================================================
class ListaDoble:
    """Lista doblemente enlazada con navegacion bidireccional y eliminacion en
    extremos o posiciones intermedias. Gestion y auditoria de registros activos.
    """

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoDoble(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            nuevo.anterior = self.cola
            self.cola = nuevo
        self.tamano += 1

    def buscar_nodo(self, folio_buscado):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, "id_boleto", None) == folio_buscado:
                return actual
            actual = actual.siguiente
        return None

    def eliminar_inicio(self):
        if self.cabeza is None:
            return None
        dato = self.cabeza.dato
        if self.cabeza is self.cola:
            self.cabeza = None
            self.cola = None
        else:
            self.cabeza = self.cabeza.siguiente
            self.cabeza.anterior = None
        self.tamano -= 1
        return dato

    def eliminar_final(self):
        if self.cola is None:
            return None
        dato = self.cola.dato
        if self.cabeza is self.cola:
            self.cabeza = None
            self.cola = None
        else:
            self.cola = self.cola.anterior
            self.cola.siguiente = None
        self.tamano -= 1
        return dato

    def eliminar_por_id(self, folio_buscado):
        nodo = self.buscar_nodo(folio_buscado)
        if nodo is None:
            return None

        # Caso 1: unico nodo
        if nodo is self.cabeza and nodo is self.cola:
            self.cabeza = None
            self.cola = None
        # Caso 2: eliminar al inicio (cabeza)
        elif nodo is self.cabeza:
            self.cabeza = nodo.siguiente
            self.cabeza.anterior = None
        # Caso 3: eliminar al final (cola)
        elif nodo is self.cola:
            self.cola = nodo.anterior
            self.cola.siguiente = None
        # Caso 4: eliminar en posicion intermedia
        else:
            nodo.anterior.siguiente = nodo.siguiente
            nodo.siguiente.anterior = nodo.anterior

        nodo.siguiente = None
        nodo.anterior = None
        self.tamano -= 1
        return nodo.dato

    def exportar_a_lista_simple(self):
        lista_tmp = ListaSimple()
        actual = self.cabeza
        while actual is not None:
            lista_tmp.insertar_final(actual.dato)
            actual = actual.siguiente
        return lista_tmp

    def mostrar_adelante(self):
        if self.cabeza is None:
            print("No hay registros activos actualmente.")
            return
        actual = self.cabeza
        pos = 1
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1

    def mostrar_atras(self):
        if self.cola is None:
            print("No hay registros activos actualmente.")
            return
        actual = self.cola
        pos = self.tamano
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.anterior
            pos -= 1


# =========================================================
# 6. LISTA CIRCULAR - Rol rotativo de personal / recursos
# =========================================================
class ListaCircular:
    """Lista circular con enlace cerrado (ultimo.siguiente = primero) y puntero
    movible de turno actual. Asignacion ciclica de personal, guardias o recursos.
    """

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.turno_actual = None
        self.tamano = 0

    def esta_vacia(self):
        return self.primero is None

    def insertar(self, dato):
        nuevo = NodoSimple(dato)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
            nuevo.siguiente = self.primero  # Enlace circular cerrado
            self.turno_actual = nuevo
        else:
            self.ultimo.siguiente = nuevo
            nuevo.siguiente = self.primero
            self.ultimo = nuevo
        self.tamano += 1

    def ver_turno_actual(self):
        if self.esta_vacia():
            return None
        return self.turno_actual.dato

    def rotar_turno(self):
        if self.esta_vacia():
            raise IndexError(
                "UNDERFLOW: No hay empleados registrados en la lista circular."
            )
        self.turno_actual = self.turno_actual.siguiente
        return self.turno_actual.dato

    def asignar_empleado(self):
        if self.esta_vacia():
            raise IndexError(
                "UNDERFLOW: No hay empleados disponibles para atender."
            )
        empleado = self.turno_actual.dato
        self.turno_actual = self.turno_actual.siguiente
        return empleado

    def mostrar(self):
        if self.esta_vacia():
            print("No hay empleados registrados en el rol circular.")
            return
        actual = self.primero
        pos = 1
        # Recorrido de una sola vuelta para evitar ciclo infinito
        while True:
            if actual is self.turno_actual:
                print(f"  {pos}. {actual.dato}  <-- EN TURNO")
            else:
                print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1
            if actual is self.primero:
                break
