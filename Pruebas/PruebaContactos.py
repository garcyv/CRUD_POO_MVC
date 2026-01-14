# Pruebas/PruebaContactos.py
'''
Este módulo alberga el conjunto de pruebas unitarias y funcionales del proyecto, 
utilizando la librería estándar de Python unittest. 

Su propósito es verificar que la lógica del Modelo (GestorContactos) funcione 
correctamente desde la perspectiva del usuario.

Las funciones principales de este archivo son:

- Asegurar la Calidad: Confirma que las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) y 
  la búsqueda se comportan como se espera.
- Prevenir Errores (Regresiones): Garantiza que los cambios futuros en el código principal no 
  rompan las funcionalidades existentes.
- Estructura unittest: Utiliza la clase unittest.TestCase y métodos que comienzan con test_ para 
  que puedan ser ejecutados automáticamente por el runner de pruebas de Python.
  
Las pruebas funcionales implementadas son:
- Verificar que un nuevo contacto se añade y se puede leer.
- Crear un contacto, actualizarlo y verificar el cambio.
- Eliminar un contacto y verificar que desaparece de la lista.
- Verificar que la búsqueda por nombre parcial funciona.
- Verificar que la búsqueda por teléfomo exácto funciona.
'''

import unittest
import sys
import os

# Ajustamos la ruta del sistema para poder importar desde el directorio padre (principal)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importamos las clases necesarias desde los archivos de origen en el directorio padre
from ModeloContacto import GestorContactos, ContactoModelo 

print("ModeloContacto importado correctamente para las pruebas.")
class TestFuncionalContactos(unittest.TestCase):
    
    def setUp(self):
        """
        Preparamos un entorno limpio antes de CADA prueba.
        Instanciamos el GestorContactos. 
        Nota: El gestor actual carga datos de ejemplo en el init, 
        por lo que cada prueba comenzará con 4 contactos precargados.
        """
        self.gestor = GestorContactos() 

    # unittest exige que los nombres de las funciones que realizan pruebas comiencen con prefijo test_
    def test_creacion_y_lectura_contacto(self):
        """
        Prueba funcional: Verificar que un nuevo contacto se añade y se puede leer.
        """
        nombre_nuevo = "Nuevo Contacto"
        telefono_nuevo = "111111111"
        email_nuevo = "nuevo@ejemplo.com"
        direccion_nueva = "Calle Nueva"
        
        # Crear un objeto ContactoModelo (la "forma" del dato)
        contacto_obj = ContactoModelo(nombre_nuevo, telefono_nuevo, email_nuevo, direccion_nueva)
        
        # 1. Acción: Añadir el contacto usando el gestor
        contactos_antes = len(self.gestor.leer_contactos())
        resultado = self.gestor.crear_contacto(contacto_obj)
        contactos_despues = len(self.gestor.leer_contactos())

        # 2. Verificación: Aserciones
        self.assertTrue(resultado) # Esperamos True como resultado de la función
        self.assertEqual(contactos_despues, contactos_antes + 1) # La lista debe crecer en 1

        # Verificar que el último elemento añadido sea el correcto
        ultimo_contacto = self.gestor.obtener_contacto_por_indice(contactos_despues - 1)
        self.assertEqual(ultimo_contacto['nombre'], nombre_nuevo)
        
        # Mensaje de éxito personalizado
        print(f"\n✅ test_creacion_y_lectura_contacto funcionó con éxito.")

    def test_flujo_actualizacion(self):
        """
        Prueba funcional: Crear un contacto, actualizarlo y verificar el cambio.
        """
        # Preparación: Sabemos que "Ana García" está en el índice 0 inicialmente
        indice_a_actualizar = 0
        nuevo_telefono = "000000000"
        
        # Crear el diccionario de datos actualizados (simulando datos que vendrían de la Vista)
        # Es vital que los datos actualizados tengan la misma estructura que un to_dict()
        datos_actualizados = {
            "nombre": "Ana García", 
            "telefono": nuevo_telefono, # CAMBIO AQUÍ
            "email": "ana@ejemplo.com", 
            "direccion": "Calle A"
        }

        # 1. Acción: Actualizar el contacto usando el gestor
        resultado_actualizacion = self.gestor.actualizar_contacto(indice_a_actualizar, datos_actualizados)
        
        # 2. Verificación: Aserciones
        self.assertTrue(resultado_actualizacion) # Verificar que la actualización fue exitosa

        # Leer el contacto actualizado para verificar el dato
        contacto_obtenido = self.gestor.obtener_contacto_por_indice(indice_a_actualizar)
        self.assertEqual(contacto_obtenido['telefono'], nuevo_telefono)
        
        # Mensaje de éxito personalizado
        print(f"\n✅ test_flujo_actualizacion funcionó con éxito.")

    def test_flujo_eliminacion(self):
        """
        Prueba funcional: Eliminar un contacto y verificar que desaparece de la lista.
        """
        # Preparación: Hay 4 contactos. Eliminamos el último (índice 3)
        indice_a_eliminar = 3 # Marta López
        contactos_antes = len(self.gestor.leer_contactos()) # 4

        # 1. Acción: Eliminar el contacto
        resultado_eliminacion = self.gestor.eliminar_contacto(indice_a_eliminar)

        # 2. Verificación: Aserciones
        self.assertTrue(resultado_eliminacion) # La eliminación debe reportarse como exitosa
        contactos_despues = len(self.gestor.leer_contactos()) # 3
        self.assertEqual(contactos_despues, contactos_antes - 1) # La lista debe reducirse en 1
        
        # Verificar que el índice 3 ya no existe (obtener_contacto_por_indice debe devolver None)
        self.assertIsNone(self.gestor.obtener_contacto_por_indice(indice_a_eliminar))

        # Mensaje de éxito personalizado
        print(f"\n✅ test_flujo_eliminacion funcionó con éxito.")
        
# --- AGREGO NUEVOS TESTS para Probar la BÚSQUEDA ---

    def test_busqueda_por_nombre(self):
        """
        Prueba funcional: Verificar que la búsqueda por nombre parcial funciona.
        Buscamos 'Luis', esperamos encontrar 2 resultados ('Luis Pérez' y 'Luis Alberto').
        """
        criterio = 'nombre'
        valor_busqueda = 'Luis'
        
        # Acción: Ejecutar la búsqueda
        resultados = self.gestor.buscar_contactos(criterio, valor_busqueda)
        
        # Verificación: Aserciones
        self.assertEqual(len(resultados), 2) # Esperamos encontrar 2 contactos que contienen 'Luis'
        self.assertEqual(resultados[0]['nombre'], 'Luis Pérez')
        self.assertEqual(resultados[1]['nombre'], 'Luis Alberto')
       
        # Mensaje de éxito personalizado
        print(f"\n✅ test_busqueda_por_nombre funcionó con éxito.")

    def test_busqueda_por_telefono(self):
        """
        Prueba funcional: Verificar que la búsqueda por teléfono exacto funciona.
        Buscamos '987654321', esperamos encontrar 1 resultado ('Luis Pérez').
        """
        criterio = 'telefono'
        valor_busqueda = '987654321'
        
        # Acción: Ejecutar la búsqueda
        resultados = self.gestor.buscar_contactos(criterio, valor_busqueda)
        
        # Verificación: Aserciones
        self.assertEqual(len(resultados), 1) # Esperamos encontrar exactamente 1 contacto
        self.assertEqual(resultados[0]['nombre'], 'Luis Pérez')
        
        # Mensaje de éxito personalizado
        print(f"\n✅ test_busqueda_por_telefono funcionó con éxito.")
        
# Esto permite ejecutar las pruebas directamente desde este archivo
if __name__ == '__main__':
    unittest.main()