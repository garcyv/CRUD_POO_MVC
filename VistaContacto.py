'''
Este módulo gestiona todo lo relacionado con la interfaz de usuario. Utiliza la entrada
y salida estándar de la consola (input/print) para comunicarse con el usuario.

Sus responsabilidades principales son:

- Mostrar Información: Presenta datos al usuario de forma legible (listas de contactos,
  resultados de búsqueda, mensajes de error, etc.).
- Recoger Entrada de Datos: Solicita y recibe la información que el usuario ingresa 
  por teclado (nombres, teléfonos, opciones del menú).
- Independencia de la lógica: La vista no sabe cómo se almacenan los datos 
  ni realiza operaciones lógicas complejas; simplemente muestra lo que el Controlador 
  le indica que muestre y pide los datos que el Controlador necesita.
'''
import os
from tabulate import tabulate

#VistaContactos responde a peticiones del Controlador e interactua con el usuario 

class VistaContactos:
    def limpiar_pantalla(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def mostrar_menu(self):
        print("\n--- Gestión de Contactos (CRUD MVC) ---")
        print("1. (C) Crear Contacto")
        print("2. (R) Ver Contactos")
        print("3. (U) Actualizar Contacto")
        print("4. (D) Eliminar Contacto")
        print("B. Buscar Contacto")
        print("5. Salir")
        return input("Seleccione una opción: ")
    
    def pedir_datos_contacto(self):
        nombre = ""
        telefono = ""
        email = ""
        
        while not nombre:
            nombre = input("Ingrese nombre (Obligatorio): ").capitalize()
        while not telefono:
            telefono = input("Ingrese teléfono (Obligatorio): ")
        while not email:
            email = input("Ingrese email (Obligatorio): ")   
        direccion = input("Ingrese dirección (Opcional): ")
        
        # Devuelve un diccionario con datos del contacto
        return {"nombre": nombre, "telefono": telefono, "email": email, "direccion": direccion}

    def pedir_datos_actualizacion(self, contacto_actual):
        print(f"\nModificando contacto: {contacto_actual['nombre']}. Presione Enter para mantener el valor actual.")
        nombre = input(f"Ingrese nombre ({contacto_actual['nombre']}): ").capitalize()
        telefono = input(f"Ingrese teléfono ({contacto_actual['telefono']}): ")
        email = input(f"Ingrese email ({contacto_actual['email']}): ")
        direccion = input(f"Ingrese dirección ({contacto_actual['direccion']}): ")
  
        # Devuelve un diccionario con nuevos datos del contacto
        return {"nombre": nombre, "telefono": telefono, "email": email, "direccion": direccion}
    
    def mostrar_contacto(self, contacto, indice=None):
        encabezado = ["Indice", "Nombre", "Teléfono", "Email", "Dirección"]
        datos = []
        if indice is not None:
             datos.append([indice, contacto['nombre'], contacto['telefono'], contacto['email'], contacto['direccion']])
        else:
             datos.append(["N/A", contacto['nombre'], contacto['telefono'], contacto['email'], contacto['direccion']])

        #Devuelve tabla con datos del contacto
        print(tabulate(datos, headers=encabezado, tablefmt="fancy_grid"))

    def mostrar_lista_contactos(self, contactos, pausar=True):
        if not contactos:
            print("No hay contactos registrados.")
        else:
            print("\n--- Lista de Contactos ---")
            encabezado = ["Indice", "Nombre", "Teléfono", "Email", "Dirección"]
            # Datos tabla es uns lista de contactos
            datos_tabla = []
            for i, contacto in enumerate(contactos):
                datos_tabla.append([i, contacto['nombre'], contacto['telefono'], contacto['email'], contacto['direccion']])
            
            print(tabulate(datos_tabla, headers=encabezado, tablefmt="fancy_grid"))
            print("--------------------------")
        
        if pausar:
            input("\nPresione Enter para volver al menú principal...")
    
    def pedir_criterio_busqueda(self):
        """
        Pide al usuario un criterio de búsqueda (nombre o teléfono) y valida la entrada.
        """
        self.limpiar_pantalla()
        while True: # Bucle para repetir hasta obtener una entrada válida

            print("\nCriterios de búsqueda:")
            print("1. Por nombre")
            print("2. Por teléfono")
            opcion = input("Seleccione criterio (1 o 2): ")

            try:
                # Intenta convertir la opción a un entero para validar que es un número
                opcion_int = int(opcion)

                if opcion_int == 1:
                    criterio = 'nombre'
                    break # Sale del bucle si la opción es válida
                elif opcion_int == 2:
                    criterio = 'teléfono'
                    break # Sale del bucle si la opción es válida
                else:
                    # Si es un número pero no 1 ni 2, mostramos un error y el bucle continúa
                    self.mostrar_mensaje("Error: Opción no válida. Por favor, ingrese 1 o 2.")
            except ValueError:
                # Este 'except' captura el error si 'int(opcion)' falla (ej. si ingresa 'a')              
                self.mostrar_mensaje("Error: Entrada inválida. Por favor, ingrese un valor numérico (1 o 2).") 
                
            # El bucle while True se repite aquí si no se usó 'break'
            self.limpiar_pantalla()
            
        valor = input(f"Ingrese el {criterio} a buscar: ")
        
        return criterio, valor

    def pedir_indice_contacto(self, accion="modificar"):
        try:
            indice_str = input(f"Ingrese el índice del contacto a {accion}: ")
            return int(indice_str)
        except ValueError:
            self.mostrar_mensaje("Error: Ingrese un número válido como índice.")
            return -1

    def mostrar_mensaje(self, mensaje):
        print(f"\n[INFO] {mensaje}")
        input("\nPresione Enter para continuar...")
