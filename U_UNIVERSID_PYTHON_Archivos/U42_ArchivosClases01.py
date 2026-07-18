class GestorArchivo:

    def __init__(self, nombre_archivo):
        """
        Inicializa el GestorArchivo con el nombre del archivo.
        """
        self.nombre_archivo = nombre_archivo
        self.archivo = None # Almacenaremos el objeto archivo aquí

    def abrir_para_lectura(self):
        """
        Abre el archivo en modo lectura.
        """
        try:
            self.archivo = open(self.nombre_archivo, 'r', encoding='utf-8')
            print(f"Archivo '{self.nombre_archivo}' abierto en modo lectura.")
            return True
        except FileNotFoundError:
            print(f"¡Error! El archivo '{self.nombre_archivo}' no fue encontrado.")
            return False
        except Exception as e:
            print(f"¡Error al abrir '{self.nombre_archivo}' para lectura: {e}")
            return False

    def leer_contenido(self):
        """
        Lee y devuelve todo el contenido del archivo.
        Requiere que el archivo esté abierto.
        """
        if self.archivo:
            try:
                contenido = self.archivo.read()
                return contenido
            except Exception as e:
                print(f"¡Error al leer el archivo: {e}")
                return None
        else:
            print("El archivo no está abierto para lectura.")
            return None

    def abrir_para_escritura(self):
        """
        Abre el archivo en modo escritura (sobrescribe si existe).
        """
        try:
            self.archivo = open(self.nombre_archivo, 'w', encoding='utf-8')
            print(f"Archivo '{self.nombre_archivo}' abierto en modo escritura.")
            return True
        except Exception as e:
            print(f"¡Error al abrir '{self.nombre_archivo}' para escritura: {e}")
            return False

    def escribir_contenido(self, texto):
        """
        Escribe el texto dado en el archivo.
        Requiere que el archivo esté abierto en modo escritura.
        """
        if self.archivo:
            try:
                self.archivo.write(texto)
                print("Contenido escrito exitosamente.")
                return True
            except Exception as e:
                print(f"¡Error al escribir en el archivo: {e}")
                return False
        else:
            print("El archivo no está abierto para escritura.")
            return False

    def cerrar_archivo(self):
        """
        Cierra el archivo si está abierto.
        """
        if self.archivo:
            self.archivo.close()
            print(f"Archivo '{self.nombre_archivo}' cerrado.")
            self.archivo = None # Restablecer el objeto archivo
        else:
            print("No hay archivo abierto para cerrar.")


# --- Uso del programa ---

# 1. Crear un gestor para un archivo que existe
gestor_existente = GestorArchivo("ejemplo.txt")
# Creamos el archivo para el ejemplo
with open("ejemplo.txt", "w", encoding='utf-8') as f:
    f.write("Hola, esto es una línea.\n")
    f.write("Esta es la segunda línea del archivo.\n")

print("\n--- Probando lectura ---")
if gestor_existente.abrir_para_lectura():
    contenido_leido = gestor_existente.leer_contenido()
    if contenido_leido is not None:
        print("\nContenido leído:")
        print(contenido_leido)
    gestor_existente.cerrar_archivo()

print("\n--- Probando escritura ---")
if gestor_existente.abrir_para_escritura():
    gestor_existente.escribir_contenido("Nuevo texto escrito desde la clase.\n")
    gestor_existente.cerrar_archivo()

# 2. Intentar leer un archivo que no existe
print("\n--- Probando archivo inexistente ---")
gestor_inexistente = GestorArchivo("no_existe.txt")
gestor_inexistente.abrir_para_lectura() # Aquí debería mostrar el error

# 3. Leer el archivo después de escribir para verificar
print("\n--- Verificando escritura ---")
if gestor_existente.abrir_para_lectura():
    print("Contenido después de la escritura:")
    print(gestor_existente.leer_contenido())
    gestor_existente.cerrar_archivo()