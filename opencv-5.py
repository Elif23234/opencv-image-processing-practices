import cv2
import mediapipe as mp

print(cv2.__version__)

class mpFace:
    def __init__(self):
        self.myFace = mp.solutions.face_detection.FaceDetection()
    def Marks(self, frame, width, height):
        frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.myFace.process(frameRGB)
        faceBoundBoxs = []
        if results.detections is not None:
            for face in results.detections:
                bBox = face.location_data.relative_bounding_box
                topLeft = (int(bBox.xmin * width), int(bBox.ymin * height))
                bottomRight = (int((bBox.xmin + bBox.width) * width), int((bBox.ymin + bBox.height) * height))
                faceBoundBoxs.append((topLeft, bottomRight))
        return faceBoundBoxs

class mpPose:
    def __init__(self, still=False, smoothData=True, minDetConf=0.5, minTrackConf=0.5):
        self.myPose = mp.solutions.pose.Pose(
            static_image_mode=still,
            model_complexity=1,
            smooth_landmarks=smoothData,
            min_detection_confidence=minDetConf,
            min_tracking_confidence=minTrackConf
        )
    def Marks(self, frame, width, height):
        frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.myPose.process(frameRGB)
        poseLandmarks = []
        if results.pose_landmarks:
            for lm in results.pose_landmarks.landmark:
                poseLandmarks.append((int(lm.x * width), int(lm.y * height)))
        return poseLandmarks

class mpHands:
    def __init__(self, maxHands=2, minDetConf=0.5, minTrackConf=0.5):
        self.hands = mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=maxHands,
            model_complexity=1,
            min_detection_confidence=minDetConf,
            min_tracking_confidence=minTrackConf
        )
    def Marks(self, frame, width, height):
        myHands = []
        handsType = []
        frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frameRGB)
        if results.multi_hand_landmarks is not None:
            for hand in results.multi_handedness:
                handType = hand.classification[0].label
                handsType.append(handType)
            for handLandMarks in results.multi_hand_landmarks:
                myHand = []
                for landMark in handLandMarks.landmark:
                    myHand.append((int(landMark.x * width), int(landMark.y * height)))
                myHands.append(myHand)
        return myHands, handsType

# Kamera ve ekran boyutu
width = 1280
height = 720
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

# Nesne algılama sınıfları
findHands = mpHands(2)
findFace = mpFace()
findPose = mpPose()

font = cv2.FONT_HERSHEY_SIMPLEX
fontColor = (0, 0, 255)

while True:
    ret, frame = cam.read()
    if not ret:
        break
    frame = cv2.resize(frame, (width, height))
    
    handsLM, handsType = findHands.Marks(frame, width, height)
    faceLoc = findFace.Marks(frame, width, height)
    poseLM = findPose.Marks(frame, width, height)
    
    if poseLM:
        for ind in [13, 14, 15, 16]:
            cv2.circle(frame, poseLM[ind], 20, (0, 255, 0), -1)

    for face in faceLoc:
        cv2.rectangle(frame, face[0], face[1], (255, 0, 0), 3)
    
    for hand, handType in zip(handsLM, handsType):
        lbl = 'Right' if handType == 'Right' else 'Left'
        cv2.putText(frame, lbl, hand[8], font, 2, fontColor, 2)

    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam', 0, 0)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
