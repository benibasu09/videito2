import cv2

cap = cv2.VideoCapture("mikulito-video.mp4")

if not cap.isOpened():
    print("Error al abrir el archivo de video")
    exit()

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or 640
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 480

out = cv2.VideoWriter(
    "salida.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    20,
    (width, height),
    False
)

if not out.isOpened():
    print("Error al crear el archivo MP4")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    _, binaria = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)

    out.write(binaria)

cap.release()
out.release()
