# Registro de asistencia por reconocimiento facial

Sistema que identifica rostros sobre video en tiempo real y registra automáticamente
la asistencia de cada persona reconocida. La detección de rostros usa MTCNN y la
identificación compara el rostro capturado contra una base de imágenes con el modelo
FaceNet, a través de DeepFace.

**Autora:** Carla Viviana García Galarza

## Cómo funciona

El flujo tiene tres etapas: preparar la base de imágenes, normalizar sus nombres y
ejecutar el reconocimiento.

| Script | Qué hace |
|---|---|
| cap.py | Recorre las imágenes de database/FOTOS y, por cada una, crea una carpeta con el nombre del archivo y mueve la imagen dentro. Deja la base con una carpeta por persona. |
| nombrar.py | Renombra a img1.jpg la imagen contenida en cada carpeta de database, para que todas sigan la misma convención. |
| asistencia.py | Abre la cámara, detecta los rostros de cada cuadro con MTCNN, recorta cada rostro y lo busca en database con DeepFace.find usando FaceNet. Si hay coincidencia, muestra en pantalla "Presente" con el nombre y agrega una línea con el nombre y la fecha y hora a asistencia/registros.txt. Si no la hay, marca el rostro como no reconocido. |

## Estructura

    proyectoExamen/
      asistencia.py       Reconocimiento y registro de asistencia
      cap.py              Organiza las imágenes en carpetas por persona
      nombrar.py          Normaliza el nombre de cada imagen
      database/           Base de rostros, una carpeta por persona
      asistencia/         Salida: registros.txt con los registros de asistencia

## Requisitos

Python 3 y las siguientes librerías:

    pip install opencv-python mtcnn deepface

DeepFace descarga los pesos del modelo FaceNet la primera vez que se ejecuta, por lo
que esa primera corrida necesita conexión a internet.

## Uso

    cd proyectoExamen
    python cap.py
    python nombrar.py
    python asistencia.py

La ventana de video se cierra con la tecla q.

asistencia.py abre la cámara con cv2.VideoCapture(1), que corresponde a una segunda
cámara conectada. Para usar la cámara integrada hay que cambiar ese valor a 0.
