class ManejadorArchivos:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo

    def leer_archivo(self):
        try:
            with open(self.nombre_archivo, 'r') as archivo:
                contenido = archivo.read()
            print(f"Contenido del archivo '{self.nombre_archivo}':\n{contenido}")
            return contenido
        except FileNotFoundError:
            print(f"¡Error! El archivo '{self.nombre_archivo}' no fue encontrado.")
            return None
        except Exception as e:
            print(f"¡Error inesperado al leer el archivo '{self.nombre_archivo}': {e}")
            return None
        finally:
            print(f"Intento de lectura del archivo '{self.nombre_archivo}' completado.")

    def escribir_archivo(self, texto):
        try:
            with open(self.nombre_archivo, 'w') as archivo:
                archivo.write(texto)
            print(f"Se escribió correctamente en el archivo '{self.nombre_archivo}'.")
            return True
        except IOError:
            print(f"¡Error! No se pudo escribir en el archivo '{self.nombre_archivo}'. Permisos denegados u otro problema de E/S.")
            return False
        except Exception as e:
            print(f"¡Error inesperado al escribir en el archivo '{self.nombre_archivo}': {e}")
            return False
        finally:
            print(f"Intento de escritura en el archivo '{self.nombre_archivo}' completado.")

# Ejemplo de uso
manejador = ManejadorArchivos("mi_archivo.txt")

# Intentar leer un archivo que probablemente no existe
contenido = manejador.leer_archivo()
print(f"Contenido leído: {contenido}\n")

# Intentar escribir en el archivo
escrito = manejador.escribir_archivo("Este es el contenido que se escribirá en el archivo.\n")
print(f"Escritura exitosa: {escrito}\n")

# Intentar leer el archivo después de escribir en él
contenido_despues_escritura = manejador.leer_archivo()
print(f"Contenido leído después de escritura: {contenido_despues_escritura}")
