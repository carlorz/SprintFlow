import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry

from models.nodo import Nodo
from services.arbol import ArbolTareas


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("🚀 SprintFlow")
        self.geometry("1300x750")

        self.arbol = ArbolTareas()

        self.crear_layout()


    # interfaz

    def crear_layout(self):

        # SIDEBAR
        self.sidebar = ctk.CTkFrame(
            self,
            width=280,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        titulo = ctk.CTkLabel(
            self.sidebar,
            text="🚀 SprintFlow",
            font=("Arial", 30, "bold")
        )

        titulo.pack(pady=40)

        subtitulo = ctk.CTkLabel(
            self.sidebar,
            text="Gestor Inteligente de Proyectos",
            font=("Arial", 14)
        )

        subtitulo.pack(pady=5)

        # boton de crear
        self.btn_crear = ctk.CTkButton(
            self.sidebar,
            text="🚀 Nuevo Proyecto",
            height=45,
            font=("Arial", 16, "bold"),
            command=self.abrir_crear_proyecto
        )

        self.btn_crear.pack(
            pady=20,
            padx=20,
            fill="x"
        )

        # boton de buscar
        self.btn_buscar = ctk.CTkButton(
            self.sidebar,
            text="🔎 Buscar Proyecto",
            height=45,
            font=("Arial", 16, "bold"),
            command=self.buscar_proyecto
        )

        self.btn_buscar.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # boton de eliminar
        self.btn_eliminar = ctk.CTkButton(
            self.sidebar,
            text="🗑️ Eliminar Proyecto",
            height=45,
            font=("Arial", 16, "bold"),
            fg_color="#c0392b",
            hover_color="#922b21",
            command=self.eliminar_proyecto
        )

        self.btn_eliminar.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # panel derecho
        self.panel = ctk.CTkFrame(self)

        self.panel.pack(
            side="right",
            expand=True,
            fill="both"
        )

        titulo_panel = ctk.CTkLabel(
            self.panel,
            text="📁 Estructura de Proyectos",
            font=("Arial", 28, "bold")
        )

        titulo_panel.pack(pady=30)

        self.label_arbol = ctk.CTkLabel(
            self.panel,
            text="",
            justify="left",
            font=("Consolas", 18)
        )

        self.label_arbol.pack(
            padx=30,
            pady=20,
            anchor="nw"
        )

        self.actualizar_vista()


    # actualizar vista

    def actualizar_vista(self):

        texto = self.arbol.mostrar_arbol()

        self.label_arbol.configure(text=texto)


    # crear proyecto

    def abrir_crear_proyecto(self):

        ventana = ctk.CTkToplevel(self)

        ventana.title("Nuevo Proyecto")
        ventana.geometry("450x650")

        titulo = ctk.CTkLabel(
            ventana,
            text="🚀 Crear Proyecto",
            font=("Arial", 24, "bold")
        )

        titulo.pack(pady=20)

        # NOMBRE
        ctk.CTkLabel(
            ventana,
            text="Nombre del Proyecto"
        ).pack(pady=5)

        entry_nombre = ctk.CTkEntry(
            ventana,
            width=300,
            height=40
        )

        entry_nombre.pack(pady=5)

        # PADRE
        ctk.CTkLabel(
            ventana,
            text="Proyecto Principal"
        ).pack(pady=5)

        entry_padre = ctk.CTkEntry(
            ventana,
            width=300,
            height=40
        )

        entry_padre.insert(0, "ROOT")

        entry_padre.pack(pady=5)

        # CATEGORIA
        ctk.CTkLabel(
            ventana,
            text="Categoría"
        ).pack(pady=5)

        combo_tipo = ctk.CTkComboBox(
            ventana,
            width=300,
            values=[
                "Proyecto",
                "Sprint",
                "Módulo",
                "Tarea"
            ]
        )

        combo_tipo.pack(pady=5)

        # PRIORIDAD
        ctk.CTkLabel(
            ventana,
            text="Prioridad"
        ).pack(pady=5)

        combo_prioridad = ctk.CTkComboBox(
            ventana,
            width=300,
            values=[
                "🔴 Alta",
                "🟡 Media",
                "🟢 Baja"
            ]
        )

        combo_prioridad.pack(pady=5)

        # FECHA
        ctk.CTkLabel(
            ventana,
            text="Fecha de Entrega"
        ).pack(pady=5)

        fecha = DateEntry(ventana)

        fecha.pack(pady=5)

        # ETIQUETAS
        ctk.CTkLabel(
            ventana,
            text="Etiquetas"
        ).pack(pady=5)

        entry_etiquetas = ctk.CTkEntry(
            ventana,
            width=300,
            height=40
        )

        entry_etiquetas.pack(pady=5)

        # DESCRIPCION
        ctk.CTkLabel(
            ventana,
            text="Descripción"
        ).pack(pady=5)

        notas = ctk.CTkTextbox(
            ventana,
            width=320,
            height=120
        )

        notas.pack(pady=10)

        # GUARDAR
        def guardar_proyecto():

            nuevo = Nodo(
                entry_nombre.get(),
                combo_tipo.get(),
                combo_prioridad.get(),
                fecha.get(),
                entry_etiquetas.get().split(","),
                notas.get("1.0", "end")
            )

            agregado = self.arbol.agregar_nodo(
                entry_padre.get(),
                nuevo
            )

            if agregado:

                messagebox.showinfo(
                    "Éxito",
                    "Proyecto creado correctamente."
                )

                self.actualizar_vista()

                ventana.destroy()

            else:

                messagebox.showerror(
                    "Error",
                    "Proyecto principal no encontrado."
                )

        boton_guardar = ctk.CTkButton(
            ventana,
            text="💾 Guardar Proyecto",
            height=45,
            command=guardar_proyecto
        )

        boton_guardar.pack(pady=25)


    # busqueda

    def buscar_proyecto(self):

        dialogo = ctk.CTkInputDialog(
            text="Ingrese el nombre del proyecto",
            title="Buscar"
        )

        nombre = dialogo.get_input()

        nodo = self.arbol.buscar_nodo(
            self.arbol.raiz,
            nombre
        )

        if nodo:

            info = f"""
📁 Nombre: {nodo.nombre}

📌 Categoría: {nodo.tipo}

⚡ Prioridad: {nodo.prioridad}

📅 Fecha: {nodo.fecha}

🏷️ Etiquetas: {nodo.etiquetas}

📝 Descripción:
{nodo.notas}
"""

            messagebox.showinfo(
                "Proyecto Encontrado",
                info
            )

        else:

            messagebox.showerror(
                "Error",
                "Proyecto no encontrado."
            )

    # eliminar

    def eliminar_proyecto(self):

        dialogo = ctk.CTkInputDialog(
            text="Nombre del proyecto a eliminar",
            title="Eliminar"
        )

        nombre = dialogo.get_input()

        eliminado = self.arbol.eliminar_nodo(
            self.arbol.raiz,
            nombre
        )

        if eliminado:

            messagebox.showinfo(
                "Éxito",
                "Proyecto eliminado correctamente."
            )

        else:

            messagebox.showerror(
                "Error",
                "Proyecto no encontrado."
            )

        self.actualizar_vista()