class Nodo:

    def __init__(
        self,
        nombre,
        tipo,
        prioridad,
        fecha,
        etiquetas,
        notas,
        completado=False
    ):

        self.nombre = nombre
        self.tipo = tipo
        self.prioridad = prioridad
        self.fecha = fecha
        self.etiquetas = etiquetas
        self.notas = notas
        self.completado = completado

        self.hijos = []

    def agregar_hijo(self, nodo):

        self.hijos.append(nodo)

    def to_dict(self):

        return {
            "nombre": self.nombre,
            "tipo": self.tipo,
            "prioridad": self.prioridad,
            "fecha": self.fecha,
            "etiquetas": self.etiquetas,
            "notas": self.notas,
            "completado": self.completado,
            "hijos": [h.to_dict() for h in self.hijos]
        }