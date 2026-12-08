# modelos.py
# Clases propias de la institucion elegida: Cine / Taquilla.
# Representan las entidades que circulan por las estructuras de datos.


class Pelicula:
    """Pelicula en cartelera."""

    def __init__(self, codigo, titulo, genero, duracion_min):
        self.codigo = codigo
        self.titulo = titulo
        self.genero = genero
        self.duracion_min = duracion_min

    def __str__(self):
        return f"[{self.codigo}] {self.titulo} ({self.genero}, {self.duracion_min} min)"


class BoletoCliente:
    """Boleto de un cliente. Recorre: Cola (taquilla) -> Matriz (butaca) +
    ListaDoble (activo en sala) -> ListaSimple (bitacora concluida)."""

    def __init__(self, id_boleto, cliente, pelicula, categoria, total):
        self.id_boleto = id_boleto
        self.cliente = cliente
        self.pelicula = pelicula
        # Categoria / Prioridad: 1 = VIP, 2 = Preferente, 3 = General
        self.categoria = categoria
        self.total = total
        self.estado = "En Fila de Taquilla"
        self.fila = None
        self.butaca = None
        self.taquillero = "Sin asignar"
        self.lentes = "Ninguno"

    def texto_categoria(self):
        if self.categoria == 1:
            return "1-VIP"
        elif self.categoria == 2:
            return "2-Preferente"
        else:
            return "3-General"

    def texto_butaca(self):
        if self.fila is not None and self.butaca is not None:
            letra_fila = chr(ord("A") + self.fila)
            return f"Fila {letra_fila} - Butaca {self.butaca + 1}"
        return "Sin butaca"

    def __str__(self):
        return (
            f"Folio: {self.id_boleto} | {self.cliente} | Pelicula: {self.pelicula} | "
            f"Cat: {self.texto_categoria()} | Total: ${self.total:.2f} | "
            f"Estado: {self.estado} | Asiento: {self.texto_butaca()} | "
            f"Atendio: {self.taquillero} | Lentes: {self.lentes}"
        )


class EmpleadoTaquilla:
    """Empleado del rol rotativo de taquilleros (Lista Circular)."""

    def __init__(self, id_empleado, nombre, puesto, turno):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.puesto = puesto
        self.turno = turno
        self.boletos_emitidos = 0

    def __str__(self):
        return (
            f"[{self.id_empleado}] {self.nombre} - {self.puesto} "
            f"(Turno: {self.turno} | Boletos emitidos: {self.boletos_emitidos})"
        )


class Lentes3D:
    """Lentes 3D sanitizados en la charola (Pila LIFO)."""

    def __init__(self, codigo, tipo, estado_higiene, talla):
        self.codigo = codigo
        self.tipo = tipo
        self.estado_higiene = estado_higiene
        self.talla = talla

    def __str__(self):
        return f"Lentes {self.codigo} - {self.tipo} ({self.estado_higiene} | Talla: {self.talla})"
