import os
import shutil

# Ruta base donde están las imágenes
ruta_base = "database/FOTOS"

# Ruta donde se crearán los directorios con los nombres de los archivos
ruta_destino = "database"

# Crear la carpeta destino si no existe
os.makedirs(ruta_destino, exist_ok=True)

# Recorrer los archivos dentro de la carpeta de fotos
for archivo in os.listdir(ruta_base):
    # Obtener la ruta completa del archivo
    ruta_archivo = os.path.join(ruta_base, archivo)
    
    # Verificar si es un archivo de imagen (evitar carpetas dentro)
    if os.path.isfile(ruta_archivo):
        # Obtener el nombre sin la extensión
        nombre_sin_extension = os.path.splitext(archivo)[0]
        
        # Crear la carpeta con el nombre del archivo
        ruta_carpeta = os.path.join(ruta_destino, nombre_sin_extension)
        os.makedirs(ruta_carpeta, exist_ok=True)
        
        # Mover la imagen a la nueva carpeta
        shutil.move(ruta_archivo, os.path.join(ruta_carpeta, archivo))

print("Proceso completado. Las imágenes fueron organizadas en carpetas con su mismo nombre.")
