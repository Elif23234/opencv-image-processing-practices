import cv2

print(cv2.__version__)

width = 640
height = 480
ypos=240


def myCallBack2(val):
    global ypos
    ypos = val

def myCallBack3(val):
    global width
    width = val

def myCallBack4(val):
    global height
    height = val

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

cv2.namedWindow('myTrackbars')
cv2.resizeWindow('myTrackbars', 400, 150)
cv2.moveWindow('myTrackbars', width, 0)

cv2.createTrackbar('Ypos', 'myTrackbars', ypos, 480, myCallBack2)
cv2.createTrackbar('Width', 'myTrackbars', width, 1080, myCallBack3)
cv2.createTrackbar('Height', 'myTrackbars', height, 720, myCallBack4)

while True:
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    ignore, frame = cam.read()
    cv2.circle(frame, (320, ypos), 100, (255, 0, 0), 1)

    cv2.imshow('my WEBCam', frame)  
    cv2.moveWindow('my WEBCam', 0, 0)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

