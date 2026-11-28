import cv2
import mediapipe as mp
import time
import numpy as np


# MediaPipe Face Mesh kurulumu (AYNI MANTIK)
mpFaceMesh = mp.solutions.face_mesh
faceMesh = mpFaceMesh.FaceMesh(False, 1, True, 0.5, 0.5)
mpDraw = mp.solutions.drawing_utils

# Çizim ayarları
drawSpecCircle = mpDraw.DrawingSpec(thickness=1, circle_radius=1, color=(0, 255, 0))
drawSpecLine = mpDraw.DrawingSpec(thickness=1, circle_radius=1, color=(255, 0, 255))

# =========================
# KAMERA AYARLARI (EKLENDİ)
# =========================
width = 1280
height = 720
fpsTarget = 30

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, fpsTarget)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

# Font ayarları (AYNI)
font = cv2.FONT_HERSHEY_SIMPLEX
fontSize = 0.3
fontColor = (0, 255, 0)
fontThick = 1

prevTime = 0

while True:
    ignore, frame = cam.read()
    if not ignore:
        break

    frame = cv2.resize(frame, (width, height))
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = faceMesh.process(frameRGB)

    if results.multi_face_landmarks != None:
        for faceLandmarks in results.multi_face_landmarks:

            mpDraw.draw_landmarks(
                frame,
                faceLandmarks,
                mpFaceMesh.FACEMESH_CONTOURS,
                drawSpecCircle,
                drawSpecLine
            )

            indx = 0
            for lm in faceLandmarks.landmark:
                xPos = int(lm.x * width)
                yPos = int(lm.y * height)
                cv2.putText(frame, str(indx), (xPos, yPos),
                            font, fontSize, fontColor, fontThick)
                indx = indx + 1
                        # =========================
            # YÜZ DIŞ HATTI (KIRMIZI)
            # =========================
            facePoints = []

            for lm in faceLandmarks.landmark:
                x = int(lm.x * width)
                y = int(lm.y * height)
                facePoints.append([x, y])

            facePoints = cv2.convexHull(
                np.array(facePoints, dtype=np.int32)
            )

            cv2.polylines(
                frame,
                [facePoints],
                isClosed=True,
                color=(0, 0, 255),   # KIRMIZI
                thickness=2
            )


    # =========================
    # FPS HESAPLAMA (EKLENDİ)
    # =========================
    currTime = time.time()
    fps = 1 / (currTime - prevTime) if prevTime != 0 else 0
    prevTime = currTime

    cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam', 0, 0)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
