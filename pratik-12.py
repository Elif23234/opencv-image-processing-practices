import cv2

# --- Değişkenler ---
evt = 0
pnt1 = (0, 0)
pnt2 = (0, 0)
drawing = False

def mouseClick(event, x, y, flags, params):
    global evt, pnt1, pnt2, drawing

    if event == cv2.EVENT_LBUTTONDOWN:
        pnt1 = (x, y)
        drawing = True
        evt = event

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            pnt2 = (x, y)

    elif event == cv2.EVENT_LBUTTONUP:
        pnt2 = (x, y)
        drawing = False
        evt = event

# --- Kamera ---
width = 1280
height = 720
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

cv2.namedWindow('Video')
cv2.setMouseCallback('Video', mouseClick)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Dikdörtgeni çiz
    if evt in [cv2.EVENT_LBUTTONDOWN, cv2.EVENT_MOUSEMOVE, cv2.EVENT_LBUTTONUP]:
        cv2.rectangle(frame, pnt1, pnt2, (0, 0, 255), 2)

    # ROI'yi ayır ve filtre uygula
    if pnt1 != pnt2:
        x0, y0 = sorted([pnt1[0], pnt2[0]])
        x1, y1 = sorted([pnt1[1], pnt2[1]])
        roi = frame[y0:y1, x0:x1]

        # Basit filtre: griye çevir
        roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        roi_color = cv2.cvtColor(roi_gray, cv2.COLOR_GRAY2BGR)  # Tekrar BGR'ye çevir ki gösterilsin

        cv2.imshow('ROI', roi_color)

    cv2.imshow('Video', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()


