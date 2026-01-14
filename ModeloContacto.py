'''
Este módulo representa la capa del Modelo en la arquitectura MVC. 
Es responsable de la estructura de los datos, la lógica de negocio y 
la persistencia (aunque en este caso, la persistencia es solo en memoria, a través de listas de Python).

Las clases clave en este módulo son:

- Persona (Clase Base/Padre): Define los atributos y métodos comunes a cualquier persona (nombre, teléfono).
- ContactoModelo (Clase Derivada/Hija): Hereda de Persona y añade detalles específicos de un 
  contacto (email, dirección). Incluye el método to_dict() para formatear los datos fácilmente.
- GestorContactos (Clase Principal del Modelo): Contiene la lógica central de la aplicación. 
  Gestiona la lista de objetos contactos y proporciona métodos para realizar todas 
  las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) y la funcionalidad de búsqueda.
'''

import sys

# SUPER CLASE (Clase Padre)
class Persona:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def get_info_basica(self):
        return f"Nombre: {self.nombre}, Teléfono: {self.telefono}"

# SUB CLASE (Clase Hija) - Hereda de Persona
class ContactoModelo(Persona):
    def __init__(self, nombre, telefono, email, direccion):
        super().__init__(nombre, telefono)
        self.email = email
        self.direccion = direccion

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "telefono": self.telefono,
            "email": self.email,
            "direccion": self.direccion
        }

class GestorContactos:
    def __init__(self):
        # Inicializamos la lista antes de usarla
        self.contactos = [] 
        # Datos de ejemplo 
        self.crear_contacto(ContactoModelo("Ana García",   "562456789", "ana@yahoo.com",    "Calle A"))
        self.crear_contacto(ContactoModelo("Luis Pérez",   "987654321", "luis.p@gm.com",    "Calle B"))
        self.crear_contacto(ContactoModelo("Luis Alberto", "978255555", "luis.a@super.com", "Calle C"))
        self.crear_contacto(ContactoModelo("Marta López",  "789266666", "marta@estado.com", "Calle D"))

    def crear_contacto(self, contacto_obj):
        self.contactos.append(contacto_obj.to_dict())
        return True

    def leer_contactos(self):
        return self.contactos

    def obtener_contacto_por_indice(self, indice):
        if 0 <= indice < len(self.contactos):
            return self.contactos[indice]
        return None

    def actualizar_contacto(self, indice, datos_actualizados_dict):
        if 0 <= indice < len(self.contactos):
            self.contactos[indice] = datos_actualizados_dict
            return True
        return False

    def eliminar_contacto(self, indice):
        if 0 <= indice < len(self.contactos):
            del self.contactos[indice]
            return True
        return False

    def buscar_contactos(self, criterio, valor):
        resultados = []
        valor_lower = valor.lower()

        for contacto in self.contactos:
            if criterio == 'nombre':
                if valor_lower in contacto['nombre'].lower():
                    resultados.append(contacto)
            elif criterio == 'telefono':
                if contacto['telefono'] == valor:
                    resultados.append(contacto)
        return resultados
