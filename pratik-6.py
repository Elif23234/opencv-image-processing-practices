import cv2
import time

cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

tLast = time.time()
fpsFILT = 30

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # ----- rectangle için boyut ve koordinatlar -----
    h, w = frame.shape[:2]
    size =80

    x1 = w // 2 - size // 2
    y1 = h // 2 - size // 2
    x2 = w // 2 + size // 2
    y2 = h // 2 + size // 2

    # ----- FPS hesaplama -----
    dT = time.time() - tLast
    if dT == 0:
        break

    fps = 1 / dT
    fpsFILT = fpsFILT * 0.9 + fps * 0.1
    tLast = time.time()

    # ----- Sol üst FPS kutusu -----
    frame[0:60, 0:200] = (255, 0, 255)

    # ----- FPS yazısı -----
    myText = str(round(fpsFILT, 1)) + " fps"
    cv2.putText(frame, myText, (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    # ----- Ortalama kare çizimi -----
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

    # ----- göster -----
    cv2.imshow("my WEbcam", frame)

    if cv2.waitKey(1) == 27:  # ESC
        break

cam.release()
cv2.destroyAllWindows()




