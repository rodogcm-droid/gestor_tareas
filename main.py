from tareas import GestorTareas

g = GestorTareas()
g.agregar("Estudiar Python")
g.agregar("Subir proyecto a GitHub")
g.completar(0)
g.listar()
print("Pendientes:", g.pendientes())