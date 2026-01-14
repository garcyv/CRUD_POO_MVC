# Importamos la clase principal que maneja la lógica de la app
from ControladorContacto import ControladorContactos

# Punto de entrada principal para ejecutar la aplicación
if __name__ == "__main__":
    app = ControladorContactos()
    app.ejecutar()
