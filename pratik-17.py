import cv2
import numpy as np

print(cv2.__version__)

# GLOBAL DEĞİŞKENLER
evt = 0
xVal = 0
yVal = 0

def mouseClick(event, xPos, yPos, flags, params):
    global evt, xVal, yVal
    if event == cv2.EVENT_LBUTTONDOWN:
        xVal = xPos
        yVal = yPos
        evt = 1


cam = cv2.VideoCapture(0)
width = 640
height = 480

cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

cv2.namedWindow("my WEBcam")
cv2.setMouseCallback("my WEBcam", mouseClick)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    if evt == 1:
        clr = frame[yVal, xVal]   # BGR
        hsv_val = cv2.cvtColor(
            np.uint8([[clr]]), cv2.COLOR_BGR2HSV
        )[0][0]

        # Renk kutusu
        colorBox = np.zeros((250, 250, 3), dtype=np.uint8)
        colorBox[:] = clr

        # HSV yazısı
        text = f"H:{hsv_val[0]}  S:{hsv_val[1]}  V:{hsv_val[2]}"
        cv2.putText(
            colorBox,
            text,
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("Color Picker", colorBox)

        print("BGR:", clr)
        print("HSV:", hsv_val)

        evt = 0

    cv2.imshow("my WEBcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
