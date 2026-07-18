class GestorArchivoSeguro:
    def __init__(self, nombre_archivo, modo='r'):
        self.nombre_archivo = nombre_archivo
        self.modo = modo
        self.archivo = None

    def __enter__(self):
        """
        Método llamado al entrar al bloque 'with'.
        Abre el archivo y lo devuelve.
        """
        try:
            self.archivo = open(self.nombre_archivo, self.modo, encoding='utf-8')
            print(f"Archivo '{self.nombre_archivo}' abierto en modo '{self.modo}'.")
            return self.archivo # Devuelve el objeto archivo para usarlo en el 'as'
        except FileNotFoundError:
            print(f"¡Error! El archivo '{self.nombre_archivo}' no fue encontrado.")
            # Podemos re-lanzar la excepción o devolver None y manejarlo afuera
            raise # Re-lanzar para que el bloque 'with' lo capture
        except Exception as e:
            print(f"¡Error al abrir '{self.nombre_archivo}': {e}")
            raise # Re-lanzar

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Método llamado al salir del bloque 'with'.
        Garantiza que el archivo se cierre.
        """
        if self.archivo:
            self.archivo.close()
            print(f"Archivo '{self.nombre_archivo}' cerrado automáticamente.")
        # Si exc_type es None, no hubo excepción. Si no, sí hubo.
        # Retornar False (o no retornar nada) propaga la excepción, True la suprime.
        return False # Propagar la excepción si ocurrió

# --- Uso del programa ---

# Creamos el archivo para el ejemplo
with open("datos_seguro.txt", "w", encoding='utf-8') as f:
    f.write("Dato 1\nDato 2\nDato 3\n")

print("\n--- Usando GestorArchivoSeguro para leer ---")
try:
    with GestorArchivoSeguro("datos_seguro.txt", 'r') as f_reader:
        contenido = f_reader.read()
        print("Contenido leído con GestorArchivoSeguro:")
        print(contenido)
except FileNotFoundError:
    print("Manejo de error: El archivo de lectura no se encontró al usar 'with'.")
except Exception as e:
    print(f"Manejo de error: Ocurrió un error inesperado al leer: {e}")


print("\n--- Usando GestorArchivoSeguro para escribir ---")
try:
    with GestorArchivoSeguro("nuevo_seguro.txt", 'w') as f_writer:
        f_writer.write("Primera línea segura.\n")
        f_writer.write("Segunda línea segura.\n")
    print("Escritura completada con GestorArchivoSeguro.")
except Exception as e:
    print(f"Manejo de error: Ocurrió un error al escribir: {e}")

print("\n--- Intentando leer un archivo que no existe con GestorArchivoSeguro ---")
try:
    with GestorArchivoSeguro("archivo_fantasma.txt", 'r') as f_non_existent:
        contenido_fantasma = f_non_existent.read()
        print(contenido_fantasma)
except FileNotFoundError:
    print("¡El archivo fantasma fue detectado y el error manejado fuera del 'with'!")
    