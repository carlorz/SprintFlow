import json
from models.nodo import Nodo


class Persistencia:

    @staticmethod
    def guardar(arbol, archivo="data/tareas.json"):

        with open(
            archivo,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                arbol.raiz.to_dict(),
                f,
                indent=4
            )

    @staticmethod
    def cargar(archivo="data/tareas.json"):

        try:

            with open(
                archivo,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)

            return Persistencia.dict_a_nodo(data)

        except:
            return None

    @staticmethod
    def dict_a_nodo(data):

        nodo = Nodo(
            data["nombre"],
            data["tipo"],
            data["prioridad"],
            data["fecha"],
            data["etiquetas"],
            data["notas"],
            data["completado"]
        )

        for hijo in data["hijos"]:

            nodo.hijos.append(
                Persistencia.dict_a_nodo(hijo)
            )

        return nodo