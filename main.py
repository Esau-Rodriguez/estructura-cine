# Programa principal: Simulacion de Taquilla y Sala de Cine
# Universidad Tecnologica de Xicotepec de Juarez - TI

from modelos import BoletoCliente, EmpleadoTaquilla, Lentes3D
from estructuras import (
    MatrizButacas,
    Cola,
    Pila,
    ListaSimple,
    ListaDoble,
    ListaCircular,
)
from ordenamiento import burbuja, quick_sort


class SistemaCine:
    """Orquesta el flujo conectado de todas las estructuras de datos."""

    def __init__(self):
        self.sala = MatrizButacas(3, 4)       # 3 filas (A-C) x 4 butacas = 12 asientos
        self.taquilla = Cola(12)              # Cola FIFO de clientes esperando boleto
        self.en_sala = ListaDoble()           # Lista doble de boletos activos en funcion
        self.empleados = ListaCircular()      # Lista circular de taquilleros en turno
        self.lentes_3d = Pila(12)             # Pila LIFO de charola de lentes 3D
        self.bitacora = ListaSimple()         # Lista simple de ventas/funciones cerradas
        self.contador_folio = 201

    def nuevo_folio(self):
        folio_actual = self.contador_folio
        self.contador_folio += 1
        return folio_actual

    # ------------------------------------------------------------------
    # Datos de prueba precargados (8 a 10 registros) para demostrar todas
    # las operaciones sin capturar datos manualmente.
    # ------------------------------------------------------------------
    def cargar_datos_prueba(self):
        self.__init__()

        # 1. Empleados en la lista circular (rol rotativo de taquilleros)
        self.empleados.insertar(EmpleadoTaquilla("EMP-01", "Laura Mendez", "Taquillera", "Matutino"))
        self.empleados.insertar(EmpleadoTaquilla("EMP-02", "Diego Paredes", "Acomodador", "Vespertino"))
        self.empleados.insertar(EmpleadoTaquilla("EMP-03", "Paola Rios", "Taquillera", "Nocturno"))
        self.empleados.insertar(EmpleadoTaquilla("EMP-04", "Andres Vega", "Supervisor Sala", "Mixto"))

        # 2. Lentes 3D sanitizados en la pila (10 lentes precargados)
        lentes_datos = [
            ("L3D-01", "IMAX 3D", "Sanitizado", "Adulto"),
            ("L3D-02", "RealD 3D", "Sanitizado", "Adulto"),
            ("L3D-03", "RealD 3D", "Sanitizado", "Infantil"),
            ("L3D-04", "IMAX 3D", "Sanitizado", "Adulto"),
            ("L3D-05", "RealD 3D", "Sanitizado", "Adulto"),
            ("L3D-06", "Dolby 3D", "Sanitizado", "Adulto"),
            ("L3D-07", "RealD 3D", "Sanitizado", "Infantil"),
            ("L3D-08", "IMAX 3D", "Sanitizado", "Adulto"),
            ("L3D-09", "Dolby 3D", "Sanitizado", "Adulto"),
            ("L3D-10", "IMAX 3D", "Sanitizado", "Adulto"),
        ]
        for codigo, tipo, higiene, talla in lentes_datos:
            self.lentes_3d.push(Lentes3D(codigo, tipo, higiene, talla))

        # 3. Tres boletos de funcion concluida en la Lista Simple (Bitacora)
        b1 = BoletoCliente(self.nuevo_folio(), "Mariana Soto", "Dune: Parte Dos", 1, 240.0)
        b1.estado = "Funcion Concluida"
        b1.taquillero = "Laura Mendez"
        b1.lentes = "L3D-00A"
        self.bitacora.insertar_final(b1)

        b2 = BoletoCliente(self.nuevo_folio(), "Luis Herrera", "Intensamente 2", 3, 95.0)
        b2.estado = "Funcion Concluida"
        b2.taquillero = "Diego Paredes"
        b2.lentes = "L3D-00B"
        self.bitacora.insertar_final(b2)

        b3 = BoletoCliente(self.nuevo_folio(), "Karla Luna", "Interstellar 3D", 2, 160.0)
        b3.estado = "Funcion Concluida"
        b3.taquillero = "Paola Rios"
        b3.lentes = "L3D-00C"
        self.bitacora.insertar_final(b3)

        # 4. Cuatro clientes que pasan por el flujo real: Cola -> Pila + Circular ->
        # Matriz + Lista Doble
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Carlos Ruiz", "Avatar 3D", 1, 260.0))
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Sofia Morales", "Avatar 3D", 2, 175.0))
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Javier Ortiz", "Avatar 3D", 3, 105.0))
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Elena Castro", "Avatar 3D", 1, 250.0))

        self.asignar_siguiente_cliente(0, 0)
        self.asignar_siguiente_cliente(0, 2)
        self.asignar_siguiente_cliente(1, 1)
        self.asignar_siguiente_cliente(2, 3)

        # 5. Tres clientes esperando en la cola de taquilla (total de 10 boletos)
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Gael Navarro", "Avatar 3D", 2, 165.0))
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Renata Flores", "Avatar 3D", 1, 270.0))
        self.taquilla.enqueue(BoletoCliente(self.nuevo_folio(), "Tomas Aguilar", "Avatar 3D", 3, 90.0))

    # ------------------------------------------------------------------
    # FLUJO CONECTADO 1: Cola -> Pila + Lista Circular -> Matriz + Lista Doble
    # ------------------------------------------------------------------
    def asignar_siguiente_cliente(self, fila=None, butaca=None):
        if self.taquilla.is_empty():
            raise IndexError("UNDERFLOW: No hay clientes esperando en la fila de taquilla.")
        if self.sala.esta_llena():
            raise OverflowError("OVERFLOW: La sala esta llena, no quedan butacas libres.")
        if self.lentes_3d.is_empty():
            raise IndexError("UNDERFLOW: No hay lentes 3D en la charola. Recargue la pila primero.")
        if self.empleados.esta_vacia():
            raise IndexError("UNDERFLOW: No hay empleados en la lista circular.")

        if fila is not None and butaca is not None:
            self.sala.validar_coordenadas(fila, butaca)
            if self.sala.matriz[fila][butaca] is not None:
                letra = chr(ord("A") + fila)
                raise ValueError(
                    f"La butaca Fila {letra} - Asiento {butaca + 1} ya esta ocupada."
                )

        # Sale de la cola, recibe lentes de la pila y se asigna empleado rotativo
        boleto = self.taquilla.dequeue()
        lentes = self.lentes_3d.pop()
        empleado = self.empleados.asignar_empleado()
        empleado.boletos_emitidos += 1

        if fila is not None and butaca is not None:
            self.sala.ocupar_butaca(fila, butaca, boleto)
            f_asig, b_asig = fila, butaca
        else:
            f_asig, b_asig = self.sala.ocupar_primera_disponible(boleto)

        # Se administra en la Lista Doble de sala
        boleto.estado = "En Sala"
        boleto.fila = f_asig
        boleto.butaca = b_asig
        boleto.taquillero = empleado.nombre
        boleto.lentes = lentes.codigo

        self.en_sala.insertar_final(boleto)
        return boleto, empleado, lentes

    # ------------------------------------------------------------------
    # FLUJO CONECTADO 2: Lista Doble + Matriz -> Lista Simple (Bitacora)
    # ------------------------------------------------------------------
    def cerrar_boleto(self, folio, al_inicio=False, cancelado=False):
        boleto = self.en_sala.eliminar_por_id(folio)
        if boleto is None:
            raise ValueError(
                f"No se encontro ningun boleto activo en sala con folio {folio}."
            )

        # Liberar la butaca exacta en la matriz
        if boleto.fila is not None and boleto.butaca is not None:
            self.sala.liberar_butaca(boleto.fila, boleto.butaca)

        boleto.fila = None
        boleto.butaca = None
        boleto.estado = "Cancelado" if cancelado else "Funcion Concluida"

        if al_inicio:
            self.bitacora.insertar_inicio(boleto)
        else:
            self.bitacora.insertar_final(boleto)
        return boleto


# =========================================================
# FUNCIONES DE APOYO PARA CONSOLA
# =========================================================
def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        try:
            num = int(input(mensaje))
            if minimo is not None and num < minimo:
                print(f"Debe ingresar un numero mayor o igual a {minimo}.")
                continue
            if maximo is not None and num > maximo:
                print(f"Debe ingresar un numero menor o igual a {maximo}.")
                continue
            return num
        except ValueError:
            print("Error: ingrese un numero entero valido.")


def pedir_flotante(mensaje):
    while True:
        try:
            num = float(input(mensaje))
            if num < 0:
                print("El total no puede ser negativo.")
                continue
            return num
        except ValueError:
            print("Error: ingrese una cantidad numerica valida.")


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Este campo no puede quedar vacio.")


# Auditoria paso a paso usando punteros siguiente y anterior de la Lista Doble
def auditar_boletos_sala(cine):
    if cine.en_sala.esta_vacia():
        print("No hay boletos activos en sala para auditar.")
        return

    actual = cine.en_sala.cabeza
    while True:
        print("\n--- AUDITORIA DE BOLETO ACTIVO (LISTA DOBLE) ---")
        print(actual.dato)
        ant = actual.anterior.dato.id_boleto if actual.anterior is not None else "None"
        sig = actual.siguiente.dato.id_boleto if actual.siguiente is not None else "None"
        print(f"Punteros: [Anterior: {ant}] <-> [Siguiente: {sig}]")
        print("[S] Siguiente | [A] Anterior | [D] Sumar dulceria al total | [Q] Salir")
        op = input("Opcion: ").strip().upper()

        if op == "S":
            if actual.siguiente is not None:
                actual = actual.siguiente
            else:
                print("Ya estas en el ultimo boleto de la sala.")
        elif op == "A":
            if actual.anterior is not None:
                actual = actual.anterior
            else:
                print("Ya estas en el primer boleto de la sala.")
        elif op == "D":
            extra = pedir_flotante("Monto extra de dulceria ($): ")
            actual.dato.total += extra
            print(f"Total actualizado a ${actual.dato.total:.2f}.")
        elif op == "Q":
            break
        else:
            print("Opcion no valida.")


# =========================================================
# MENU PRINCIPAL
# =========================================================
def menu():
    cine = SistemaCine()
    cine.cargar_datos_prueba()

    print("=====================================================")
    print("  SISTEMA DE TAQUILLA Y SALA DE CINE - ESTRUCTURAS")
    print("  (Datos de prueba precargados: 10 boletos)")
    print("=====================================================")

    while True:
        print("\n---------------- MENU PRINCIPAL ----------------")
        print("1. Ver estado general y Mapa de Butacas (Matriz 2D)")
        print("2. Fila de Taquilla (Cola FIFO)")
        print("3. Vender boleto y asignar butaca (Flujo conectado)")
        print("4. Boletos activos en sala (Lista Doble)")
        print("5. Finalizar / Cancelar boleto (Libera butaca -> Lista Simple)")
        print("6. Rol de Taquilleros (Lista Circular)")
        print("7. Charola de Lentes 3D (Pila LIFO)")
        print("8. Bitacora de ventas cerradas (Lista Simple)")
        print("9. Reportes ordenados (Burbuja y Quick Sort)")
        print("10. Reiniciar y recargar datos de prueba")
        print("0. Salir")
        print("------------------------------------------------")

        try:
            opcion = pedir_entero("Elige una opcion: ", 0, 10)

            if opcion == 0:
                print("Saliendo del sistema de cine...")
                break

            elif opcion == 1:
                print("\n..ESTADO GENERAL DEL CINE..")
                print(f"Clientes en fila de taquilla: {cine.taquilla.tamano}/{cine.taquilla.limite}")
                print(f"Boletos activos en sala: {cine.en_sala.tamano}")
                print(f"Ventas cerradas en bitacora: {cine.bitacora.tamano}")
                print(f"Lentes 3D disponibles en pila: {cine.lentes_3d.tamano}/{cine.lentes_3d.limite}")
                emp = cine.empleados.ver_turno_actual()
                print(f"Empleado en turno actual: {emp.nombre if emp else 'Ninguno'}")
                cine.sala.mostrar()

            elif opcion == 2:
                print("\n--- FILA DE TAQUILLA (COLA FIFO) ---")
                print("1. Formar nuevo cliente (enqueue)")
                print("2. Ver siguiente cliente (peek)")
                print("3. Mostrar fila completa")
                sub = pedir_entero("Opcion: ", 1, 3)

                if sub == 1:
                    cliente = pedir_texto("Nombre del cliente: ")
                    pelicula = pedir_texto("Pelicula: ")
                    cat = pedir_entero("Categoria (1=VIP, 2=Preferente, 3=General): ", 1, 3)
                    total = pedir_flotante("Total del boleto ($): ")
                    nuevo = BoletoCliente(cine.nuevo_folio(), cliente, pelicula, cat, total)
                    cine.taquilla.enqueue(nuevo)
                    print("Cliente formado en la fila de taquilla.")
                elif sub == 2:
                    frente = cine.taquilla.peek()
                    if frente is None:
                        print("La fila de taquilla esta vacia.")
                    else:
                        print("Siguiente por atender:", frente)
                elif sub == 3:
                    cine.taquilla.mostrar()

            elif opcion == 3:
                print("\n--- VENDER BOLETO Y ASIGNAR BUTACA ---")
                siguiente = cine.taquilla.peek()
                if siguiente is None:
                    raise IndexError("UNDERFLOW: No hay clientes esperando en taquilla.")

                print("Cliente al frente:", siguiente)
                cine.sala.mostrar()
                print("1. Asignar primera butaca libre automaticamente")
                print("2. Elegir Fila y Butaca manualmente")
                modo = pedir_entero("Opcion: ", 1, 2)

                if modo == 1:
                    bol, emp, len3d = cine.asignar_siguiente_cliente()
                else:
                    f = pedir_entero(f"Numero de Fila (1=A, 2=B, 3=C): ") - 1
                    b = pedir_entero(f"Numero de Butaca (1-{cine.sala.columnas}): ") - 1
                    bol, emp, len3d = cine.asignar_siguiente_cliente(f, b)

                print("\nVenta e ingreso a sala completados:")
                print(f"  Cliente: {bol.cliente} (Folio: {bol.id_boleto})")
                print(f"  Asiento asignado: {bol.texto_butaca()}")
                print(f"  Atendido por: {emp.nombre}")
                print(f"  Lentes entregados: {len3d.codigo} - {len3d.tipo}")

            elif opcion == 4:
                print("\n--- BOLETOS ACTIVOS EN SALA (LISTA DOBLE) ---")
                print("1. Mostrar del primero al ultimo (adelante)")
                print("2. Mostrar del ultimo al primero (atras)")
                print("3. Auditoria paso a paso (siguiente / anterior)")
                sub = pedir_entero("Opcion: ", 1, 3)

                if sub == 1:
                    cine.en_sala.mostrar_adelante()
                elif sub == 2:
                    cine.en_sala.mostrar_atras()
                elif sub == 3:
                    auditar_boletos_sala(cine)

            elif opcion == 5:
                print("\n--- FINALIZAR O CANCELAR BOLETO EN SALA ---")
                if cine.en_sala.esta_vacia():
                    print("No hay boletos activos en sala.")
                else:
                    cine.en_sala.mostrar_adelante()
                    folio = pedir_entero("Folio del boleto a cerrar: ", 1)
                    tipo = pedir_entero("Motivo: (1) Funcion concluida | (2) Cancelacion: ", 1, 2)
                    pos = pedir_entero("Guardar en bitacora al (1) Final o (2) Inicio: ", 1, 2)
                    bol = cine.cerrar_boleto(
                        folio,
                        al_inicio=(pos == 2),
                        cancelado=(tipo == 2),
                    )
                    print("Boleto cerrado y butaca liberada:", bol)

            elif opcion == 6:
                print("\n--- ROL DE TAQUILLEROS (LISTA CIRCULAR) ---")
                print("1. Mostrar rol completo de empleados")
                print("2. Ver empleado en turno actual")
                print("3. Rotar al siguiente empleado")
                print("4. Agregar nuevo empleado")
                sub = pedir_entero("Opcion: ", 1, 4)

                if sub == 1:
                    cine.empleados.mostrar()
                elif sub == 2:
                    emp = cine.empleados.ver_turno_actual()
                    print("Turno actual:", emp if emp else "Sin empleados")
                elif sub == 3:
                    nuevo_emp = cine.empleados.rotar_turno()
                    print("Turno rotado. Ahora esta en turno:", nuevo_emp)
                elif sub == 4:
                    id_e = pedir_texto("ID empleado (ej. EMP-05): ")
                    nom = pedir_texto("Nombre: ")
                    puesto = pedir_texto("Puesto (Taquillera/Acomodador): ")
                    tur = pedir_texto("Turno: ")
                    cine.empleados.insertar(EmpleadoTaquilla(id_e, nom, puesto, tur))
                    print("Empleado agregado al rol circular.")

            elif opcion == 7:
                print("\n--- CHAROLA DE LENTES 3D (PILA LIFO) ---")
                print("1. Apilar nuevos lentes sanitizados (push)")
                print("2. Retirar lentes superiores (pop)")
                print("3. Ver lentes en la cima (peek)")
                print("4. Mostrar pila de lentes")
                sub = pedir_entero("Opcion: ", 1, 4)

                if sub == 1:
                    cod = pedir_texto("Codigo de lentes (ej. L3D-15): ")
                    tipo = pedir_texto("Tipo (IMAX 3D / RealD 3D / Dolby 3D): ")
                    talla = pedir_texto("Talla (Adulto / Infantil): ")
                    cine.lentes_3d.push(Lentes3D(cod, tipo, "Sanitizado", talla))
                    print("Lentes apilados en la cima.")
                elif sub == 2:
                    retirados = cine.lentes_3d.pop()
                    print("Lentes retirados:", retirados)
                elif sub == 3:
                    cima = cine.lentes_3d.peek()
                    print("Elemento en la cima:", cima if cima else "Pila vacia")
                elif sub == 4:
                    cine.lentes_3d.mostrar()

            elif opcion == 8:
                print("\n--- BITACORA DE VENTAS CERRADAS (LISTA SIMPLE) ---")
                print("1. Mostrar bitacora completa")
                print("2. Buscar boleto por folio")
                print("3. Insertar registro manual (inicio o final)")
                sub = pedir_entero("Opcion: ", 1, 3)

                if sub == 1:
                    cine.bitacora.mostrar()
                elif sub == 2:
                    fol_b = pedir_entero("Folio a buscar: ", 1)
                    encontrado = cine.bitacora.buscar_por_id(fol_b)
                    if encontrado is not None:
                        print("Encontrado:", encontrado)
                    else:
                        print("No se encontro ningun boleto con ese folio.")
                elif sub == 3:
                    cli = pedir_texto("Nombre del cliente: ")
                    peli = pedir_texto("Pelicula: ")
                    cat = pedir_entero("Categoria (1=VIP, 2=Preferente, 3=General): ", 1, 3)
                    tot = pedir_flotante("Total pagado ($): ")
                    reg = BoletoCliente(cine.nuevo_folio(), cli, peli, cat, tot)
                    reg.estado = "Funcion Concluida"
                    donde = pedir_entero("Insertar al (1) Inicio o (2) Final: ", 1, 2)
                    if donde == 1:
                        cine.bitacora.insertar_inicio(reg)
                    else:
                        cine.bitacora.insertar_final(reg)
                    print("Registro agregado a la bitacora.")

            elif opcion == 9:
                print("\n--- REPORTES ORDENADOS ---")
                print("Datos a ordenar: 1=Bitacora de Ventas | 2=Boletos Activos en Sala")
                fuente = pedir_entero("Elige fuente: ", 1, 2)

                if fuente == 1:
                    lista_base = cine.bitacora
                else:
                    lista_base = cine.en_sala.exportar_a_lista_simple()

                if lista_base.esta_vacia():
                    print("No hay registros para ordenar.")
                    continue

                print("Algoritmo: 1=Burbuja (Bubble Sort) | 2=Quick Sort")
                alg = pedir_entero("Elige algoritmo: ", 1, 2)

                print("Criterio: 1=Folio (ID) | 2=Categoria (Prioridad) | 3=Total (Monto)")
                c_op = pedir_entero("Elige criterio: ", 1, 3)
                criterio = "id" if c_op == 1 else ("categoria" if c_op == 2 else "total")

                print("Orden: 1=Ascendente | 2=Descendente")
                d_op = pedir_entero("Elige orden: ", 1, 2)
                ascendente = (d_op == 1)

                if alg == 1:
                    nombre_alg = "BUBBLE SORT"
                    ordenada = burbuja(lista_base, criterio, ascendente)
                else:
                    nombre_alg = "QUICK SORT"
                    ordenada = quick_sort(lista_base, criterio, ascendente)

                sentido = "Ascendente" if ascendente else "Descendente"
                print(f"\n..REPORTE ORDENADO CON {nombre_alg} ({criterio.upper()} - {sentido})..")
                ordenada.mostrar()

            elif opcion == 10:
                cine.cargar_datos_prueba()
                print("Sistema reiniciado con los 10 boletos de prueba.")

        except (ValueError, IndexError, OverflowError) as error:
            print(f"\n[AVISO] {error}")
        except KeyboardInterrupt:
            print("\nPrograma detenido por el usuario.")
            break


if __name__ == "__main__":
    menu()
