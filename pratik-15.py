import cv2

print(cv2.__version__)

# ---------------- CALLBACK FONKSİYONLARI ----------------


def myCallBack3(val):
    global myRad
    myRad = val

def myCallBack4(val):
    global myThick
    myThick = val

# ---------------- BAŞLANGIÇ DEĞERLERİ ----------------

myRad = 50
myThick = 2

width = 640
height = 480

# ---------------- WEBCAM ----------------
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

# ---------------- TRACKBAR PENCERESİ ----------------
cv2.namedWindow('myTrackbars')
cv2.resizeWindow('myTrackbars', 400, 150)
cv2.moveWindow('myTrackbars', width, 0)


cv2.createTrackbar('radius', 'myTrackbars', myRad, int(height/2), myCallBack3)
cv2.createTrackbar('thick', 'myTrackbars', myThick, 7, myCallBack4)

# ---------------- ANA DÖNGÜ ----------------
while True:
    ignore, frame = cam.read()

    if myThick <= 0:
        myThick = 1

    cv2.circle(frame, (320, 240), myRad, (255, 0, 0), myThick)

    cv2.imshow('my WEBCam', frame)
    cv2.moveWindow('my WEBCam', 0, 0)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

