import os

# Ruta base donde están las carpetas con las imágenes
ruta_base = "database"

# Recorrer cada carpeta en la ruta base
for carpeta in os.listdir(ruta_base):
    ruta_carpeta = os.path.join(ruta_base, carpeta)

    # Verificar si es un directorio
    if os.path.isdir(ruta_carpeta):
        # Obtener la lista de archivos en la carpeta (debería haber solo una imagen)
        archivos = os.listdir(ruta_carpeta)
        
        if archivos:
            ruta_original = os.path.join(ruta_carpeta, archivos[0])  # Primer archivo encontrado
            ruta_nueva = os.path.join(ruta_carpeta, "img1.jpg")

            # Renombrar el archivo
            os.rename(ruta_original, ruta_nueva)
            print(f"Renombrado: {ruta_original} → {ruta_nueva}")

print("Proceso completado. Todas las imágenes fueron renombradas a 'img1.jpg'.")
