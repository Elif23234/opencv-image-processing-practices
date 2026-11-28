import cv2

# --- Değişkenlerin Başlangıç Değerleri ---
evt = 0
pnt1 = (0, 0)
pnt2 = (0, 0)
drawing = False  # Fare basılı mı kontrol

# --- Mouse Callback Fonksiyonu ---
def mouseClick(event, xPos, yPos, flags, params):
    global evt, pnt1, pnt2, drawing

    if event == cv2.EVENT_LBUTTONDOWN:
        pnt1 = (xPos, yPos)
        drawing = True
        evt = event
        print("Fare Basildi:", event)

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            pnt2 = (xPos, yPos)

    elif event == cv2.EVENT_LBUTTONUP:
        pnt2 = (xPos, yPos)
        drawing = False
        evt = event
        print("Fare Birakildi:", event)

# --- Kamera Ayarları ---
width = 1280
height = 720
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

cv2.namedWindow('my WEBcam')
cv2.setMouseCallback('my WEBcam', mouseClick)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # --- Orijinal videoda dikdörtgen çiz ---
    if evt in [cv2.EVENT_LBUTTONDOWN, cv2.EVENT_MOUSEMOVE, cv2.EVENT_LBUTTONUP]:
        cv2.rectangle(frame, pnt1, pnt2, (0, 0, 255), 2)

    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam', 0, 0)

    # --- ROI'yi ayrı pencerede göster ---
    if pnt1 != pnt2:
        x0, y0 = pnt1
        x1, y1 = pnt2
        # negatif koordinat veya ters çizim durumunu düzelt
        x0, x1 = sorted([x0, x1])
        y0, y1 = sorted([y0, y1])
        roi_frame = frame[y0:y1, x0:x1]
        cv2.imshow('ROI', roi_frame)

    # ESC veya 'q' ile çıkış
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
