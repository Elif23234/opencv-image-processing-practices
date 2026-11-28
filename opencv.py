import cv2
import mediapipe as mp
print(cv2.__version__)

width=640
height=360
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))

hands = mp.solutions.hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mpDraw=mp.solutions.drawing_utils

while True:
    myHands=[]
    ignore,  frame = cam.read()
    frame=cv2.resize(frame,(width,height))
    frameRGB=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    results=hands.process(frameRGB)
    print(results)

    if results.multi_hand_landmarks != None:
        for handLandMarks in results.multi_hand_landmarks:
            myHand=[]
            print(handLandMarks) 
            #mpDraw.draw_landmarks(frame,handLandMarks,mp.solutions.hands.HAND_CONNECTIONS)
            for Landmark in handLandMarks.landmark:
                print((Landmark.x,Landmark.y))
                myHand.append((int(Landmark.x*width),int(Landmark.y*height)))
            print('') 
            print(myHand) 
            # sadece burayı düzelttim: cv2.circle için int tuple gerekli
            if len(myHand) > 20:
                cv2.circle(frame, tuple(map(int, myHand[18])), 10, (255,0,255), -1)
                myHands.append(myHand)
                print(myHands)
                print('')            
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',0,0)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()

