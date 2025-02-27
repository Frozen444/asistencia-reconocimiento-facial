import cv2
import os
from deepface import DeepFace
from mtcnn import MTCNN
from datetime import datetime

# Ruta de la base de datos (carpeta con imágenes organizadas por nombre de estudiante)
DB_PATH = "database"

# Inicializar detector de rostros MTCNN
detector = MTCNN()

# Crear carpeta de asistencia si no existe
if not os.path.exists("asistencia"): 
    os.makedirs("asistencia")

# Iniciar captura de video
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    # Reducir la resolución antes de analizar
    frame = cv2.resize(frame, (640, 480))  # Reduce el tamaño para acelerar el procesamiento
    if not ret:
        break
    
    # Detectar rostros en el frame
    faces = detector.detect_faces(frame)
    
    for face in faces:
        x, y, w, h = face["box"]
        rostro = frame[y:y+h, x:x+w]
        rostro_path = "captura.jpg"
        rostro = cv2.cvtColor(rostro, cv2.COLOR_BGR2RGB)  # Convierte de BGR a RGB
        cv2.imwrite(rostro_path, rostro)
        
        try:
            # Buscar coincidencias en la base de datos usando FaceNet
            result = DeepFace.find(img_path=rostro_path, db_path=DB_PATH, model_name="Facenet", enforce_detection=False)
            
            if len(result) > 0 and len(result[0]) > 0:
                nombre = os.path.basename(result[0]["identity"][0]).split(".")[0]
                fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Registrar asistencia en archivo de texto
                with open("asistencia/registros.txt", "a") as f:
                    f.write(f"{nombre}, {fecha_hora}\n")
                
                # Mostrar nombre en pantalla
                cv2.putText(frame, f"Presente: {nombre}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "No reconocido", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        except Exception as e:
            print("Error en reconocimiento:", e)
    
    # Mostrar video
    cv2.imshow("Asistencia Automatica", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

