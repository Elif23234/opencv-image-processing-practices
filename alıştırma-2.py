import cv2
print(cv2.__version__)

class mpHands:
    import mediapipe as mp
    def __init__(self, maxHands=2, tol1=.5, tol2=.5):
        self.hands = self.mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=maxHands,
            min_detection_confidence=tol1,
            min_tracking_confidence=tol2
        )

    def Marks(self, frame):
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
                    myHand.append((
                        int(landMark.x * width),
                        int(landMark.y * height)
                    ))
                myHands.append(myHand)

        return myHands, handsType


width = 1280
height = 720

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

findHands = mpHands(2)
paddlewidth=25
paddleheight=125
paddlecolor=(255,0,255)
ballradius=25
ballcolor=(255,0,0)
xpos=int(width/2)
ypos=int(height/2)
deltax=3
deltay=3
font=cv2.FONT_HERSHEY_SIMPLEX
fontheight=5
fontweight=5
fontcolor=(0,0,255)
ylefttip=0
yrighttip=0
scoreleft=0
scoreright=0

while True:
    ret, frame = cam.read()
    if not ret:
        continue

    frame = cv2.resize(frame, (width, height))
    cv2.circle(frame,(xpos,ypos),ballradius,ballcolor,-1)
    cv2.putText(frame,str(scoreleft),(50,125),font,fontheight,fontcolor,fontweight)
    cv2.putText(frame,str(scoreright),(width-100,125),font,fontheight,fontcolor,fontweight)
    
    handData, handsType = findHands.Marks(frame)

    for hand, handType in zip(handData, handsType):
        # if handType == 'Right':
        #     handColor = (255, 0, 0)
        # if handType == 'Left':
        #     handColor = (0, 0, 255)

        #for ind in [0, 5, 6, 7, 8]:
        #    cv2.circle(frame, hand[ind], 15, handColor, 5)
        if handType=='Left':
            ylefttip=hand[8][1]
        if handType=='Right':
            yrighttip=hand[8][1]
            
    cv2.rectangle(
    frame,
    (0, int(ylefttip - paddleheight/2)),
    (paddlewidth, int(ylefttip + paddleheight/2)),
    paddlecolor,
    -1
)
    cv2.rectangle(
    frame,
    (width-paddlewidth, int(yrighttip - paddleheight/2)),
    (width, int(yrighttip + paddleheight/2)),
    paddlecolor,
    -1
)
   
    topballedge=ypos-ballradius
    bottomballedge=ypos+ballradius
    leftballedge=xpos-ballradius
    rightballedge=xpos+ballradius
    if topballedge<=0:
        deltay=deltay*(-1)
    if bottomballedge>=height:
        deltay=deltay*(-1)
    if leftballedge<=paddlewidth:
        if ypos>=int(ylefttip-paddleheight/2)and ypos<=int(ylefttip+paddleheight/2):
            deltax=deltax*(-1)
        else:
            xpos=int(width/2)
            ypos=int(height/2)
            scoreright=scoreright+1
    if rightballedge>=width-paddlewidth:
        if ypos>=int(yrighttip-paddleheight/2)and ypos<=int(yrighttip+paddleheight/2):
            deltax=deltax*(-1)
        else:
            xpos=int(width/2)
            ypos=int(height/2)
            scoreleft=scoreleft+1
    xpos=xpos+deltax
    ypos=ypos+deltay
        
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam', 0, 0)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
