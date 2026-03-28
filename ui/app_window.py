
import tkinter as tk 
from tkinter import ttk
from services.task_service import TaskService
from repository.task_repository import TaskRepository

class AppWindow:
    def _init_(self, root):
        self.root = root
        self.root.title("gestion de tareas")

        self.service = TaskService(TaskRepository())
        self.titulo_entry.pack()

        self.descripcion_entry = tk.entry(root)
        self.descripcion_entry.pack()

        self.boton = tk.Button(root, text="agregar tarea",command=self.agregar_tarea)
        self.boton.pack()

        self.tree = ttk.Treeview(root, columns=("id", "titulo", "descripcion"), show="headings")
        self.tree.heading("id", text="id")
        self.tree.heading("titulo", text="titulo")
        self.tree.heading("descripcion", text="descripcion")

        self.cargar_tareas()

    def cargar_tareas(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

            tareas = self.service.get_task()

            for tarea in tareas:
                self.tree.insert("", "end", values=(tarea.id, tarea.titulo, tarea.descripcion))
                
