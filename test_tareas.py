import unittest
from tareas import GestorTareas


class TestGestorTareas(unittest.TestCase):

    def test_agregar(self):
        g = GestorTareas()
        g.agregar("Tarea 1")
        self.assertEqual(len(g.tareas), 1)

    def test_agregar_vacia(self):
        g = GestorTareas()
        with self.assertRaises(ValueError):
            g.agregar("   ")

    def test_completar(self):
        g = GestorTareas()
        g.agregar("Tarea 1")
        g.completar(0)
        self.assertEqual(g.pendientes(), 0)


if __name__ == "__main__":
    unittest.main()