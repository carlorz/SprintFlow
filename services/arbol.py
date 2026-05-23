from models.nodo import Nodo


class ArbolTareas:

    def __init__(self):

        self.raiz = Nodo(
            "ROOT",
            "Proyecto",
            "Alta",
            "",
            [],
            ""
        )

  # agregar nodo
    def agregar_nodo(self, padre_nombre, nuevo_nodo):

        padre = self.buscar_nodo(
            self.raiz,
            padre_nombre
        )

        if padre:

            padre.agregar_hijo(nuevo_nodo)
            return True

        return False


    # busqueda dfs

    def buscar_nodo(self, nodo, nombre):

        if nodo.nombre == nombre:
            return nodo

        for hijo in nodo.hijos:

            encontrado = self.buscar_nodo(
                hijo,
                nombre
            )

            if encontrado:
                return encontrado

        return None


    # eliminar

    def eliminar_nodo(self, padre, nombre):

        for hijo in padre.hijos:

            if hijo.nombre == nombre:

                padre.hijos.remove(hijo)
                return True

            eliminado = self.eliminar_nodo(
                hijo,
                nombre
            )

            if eliminado:
                return True

        return False


    # ver arbol

    def mostrar_arbol(self, nodo=None, nivel=0):

        if nodo is None:
            nodo = self.raiz

        resultado = ""

        if nodo.nombre != "ROOT":

            resultado += (
                "   " * nivel
                + f"📁 {nodo.nombre}\n"
            )

        for hijo in nodo.hijos:

            resultado += self.mostrar_arbol(
                hijo,
                nivel + 1
            )

        return resultado


    # calculo del progreso

    def calcular_progreso(self, nodo):

        if not nodo.hijos:
            return 1 if nodo.completado else 0

        total = 0

        for hijo in nodo.hijos:

            total += self.calcular_progreso(hijo)

        return total / len(nodo.hijos)