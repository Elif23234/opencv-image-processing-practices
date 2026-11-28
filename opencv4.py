import cv2
import mediapipe as mp

print(cv2.__version__)

width = 1280
height = 720

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

pose = mp.solutions.pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    smooth_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mpdraw = mp.solutions.drawing_utils

circleradius = 10
circlecolor = (0, 0, 255)
circlethinks = 4

eyecolor = (255, 0, 0)
eyeradius = 3
eyethickness = -1

while True:
    ret, frame = cam.read()
    if not ret:
        break

    frame = cv2.resize(frame, (width, height))
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frameRGB)

    landmarks = []

    if results.pose_landmarks is not None:
        for lm in results.pose_landmarks.landmark:
            landmarks.append((int(lm.x * width), int(lm.y * height)))

        # ÖRNEK NOKTALAR
        cv2.circle(frame, landmarks[0], circleradius, circlecolor, circlethinks)  # burun
        cv2.circle(frame, landmarks[2], eyeradius, eyecolor, eyethickness)        # sol göz

    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam', 0, 0)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()



 