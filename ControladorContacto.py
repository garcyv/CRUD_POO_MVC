'''
Este módulo contiene la clase ControladorContacto, que gestiona el flujo de la aplicación y 
la interacción del usuario.

Sus responsabilidades principales son:

- Manejar la entrada del usuario: Recibe las opciones del menú seleccionadas por el usuario 
(ej. "1" para crear, "B" para buscar).
- Coordinar acciones: Decide qué métodos del Modelo deben ejecutarse (ej. gestor.crear_contacto())
y qué información debe mostrar la Vista (ej. vista.mostrar_menu()).
- Validación básica de flujo: Se asegura de que la secuencia de operaciones sea lógica
(ej. no intentar eliminar un contacto si la lista está vacía).

En resumen, el controlador es el "cerebro" que une la interfaz de usuario con la lógica de negocio,
pero no realiza cálculos ni dibuja la interfaz por sí mismo.
'''

import sys
# Importamos las clases necesarias de nuestros otros archivos
from ModeloContacto import GestorContactos, ContactoModelo
from VistaContacto import VistaContactos

class ControladorContactos:
    def __init__(self):
        self.modelo_gestor = GestorContactos()
        self.vista = VistaContactos()

    def ejecutar(self):
        """Bucle principal de la aplicación."""
        while True:
            self.vista.limpiar_pantalla() 
            opcion = self.vista.mostrar_menu()
            self.vista.limpiar_pantalla() 

            if opcion == '1':
                self.crear_contacto()
            elif opcion == '2':
                self.ver_contactos(pausar_despues=True)
            elif opcion == '3':
                self.actualizar_contacto()
            elif opcion == '4':
                self.eliminar_contacto()
            elif opcion.upper() == 'B':
                self.buscar_contacto()
            elif opcion == '5':
                self.vista.mostrar_mensaje("Saliendo de la aplicación.")
                sys.exit()
            else:
                self.vista.mostrar_mensaje("Opción no válida. Intente de nuevo.")

    def crear_contacto(self):
        datos = self.vista.pedir_datos_contacto()
        nuevo_contacto_obj = ContactoModelo(**datos) # utilizamos desempaquetado de diccionario
        if self.modelo_gestor.crear_contacto(nuevo_contacto_obj):
            self.vista.mostrar_mensaje("Contacto creado exitosamente.")

    def ver_contactos(self, pausar_despues=True):
        contactos = self.modelo_gestor.leer_contactos()
        self.vista.mostrar_lista_contactos(contactos, pausar=pausar_despues)

    def actualizar_contacto(self):
        contactos = self.modelo_gestor.leer_contactos()
        self.vista.mostrar_lista_contactos(contactos, pausar=False)

        indice = self.vista.pedir_indice_contacto(accion="modificar")

        if indice != -1:
            contacto_existente = self.modelo_gestor.obtener_contacto_por_indice(indice)
            if contacto_existente is None:
                self.vista.mostrar_mensaje("Índice de contacto no válido.")
                return

            datos_parciales = self.vista.pedir_datos_actualizacion(contacto_existente)
            
            datos_finales = {
                "nombre": datos_parciales["nombre"] if datos_parciales["nombre"] else contacto_existente["nombre"],
                "telefono": datos_parciales["telefono"] if datos_parciales["telefono"] else contacto_existente["telefono"],
                "email": datos_parciales["email"] if datos_parciales["email"] else contacto_existente["email"],
                "direccion": datos_parciales["direccion"] if datos_parciales["direccion"] else contacto_existente["direccion"],
            }

            if not all([datos_finales["nombre"], datos_finales["telefono"], datos_finales["email"]]):
                 self.vista.mostrar_mensaje("Error: Nombre, teléfono y email no pueden quedar vacíos.")
                 return
            
            if self.modelo_gestor.actualizar_contacto(indice, datos_finales):
                self.vista.mostrar_mensaje("Contacto actualizado exitosamente.")
            else:
                self.vista.mostrar_mensaje("Hubo un error al actualizar el contacto.")
        

    def eliminar_contacto(self):
        contactos = self.modelo_gestor.leer_contactos()
        self.vista.mostrar_lista_contactos(contactos, pausar=False)

        indice = self.vista.pedir_indice_contacto(accion="eliminar")
        if indice != -1:
            if self.modelo_gestor.eliminar_contacto(indice):
                self.vista.mostrar_mensaje("Contacto eliminado exitosamente.")
            else:
                self.vista.mostrar_mensaje("Índice de contacto no válido.")
        
    
    def buscar_contacto(self):
        criterio, valor = self.vista.pedir_criterio_busqueda()
        resultados = self.modelo_gestor.buscar_contactos(criterio, valor)
        
        if not resultados:
            self.vista.mostrar_mensaje(f"No se encontraron contactos para '{valor}' usando el criterio '{criterio}'.")

        self.vista.mostrar_lista_contactos(resultados, pausar=True)
