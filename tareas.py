"""Módulo con la clase GestorTareas."""


class GestorTareas:
    """Administra una lista de tareas pendientes y completadas."""

    def __init__(self):
        """Crea un gestor sin tareas."""
        self.tareas = []

    def agregar(self, descripcion):
        """Agrega una tarea nueva; no acepta textos vacíos."""
        if not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self.tareas.append({"descripcion": descripcion, "hecha": False})

    def completar(self, indice):
        """Marca como hecha la tarea en la posición indicada."""
        self.tareas[indice]["hecha"] = True

    def pendientes(self):
        """Devuelve cuántas tareas faltan por hacer."""
        return sum(1 for t in self.tareas if not t["hecha"])

    def listar(self):
        """Imprime las tareas con su número y estado."""
        for i, t in enumerate(self.tareas):
            marca = "x" if t["hecha"] else " "
            print(f"{i}. [{marca}] {t['descripcion']}")