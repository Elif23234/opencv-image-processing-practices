import cv2
print(cv2.__version__)

class mpHands:
    import mediapipe as mp
    def __init__(self,maxHands=2,tol1=.5,tol2=.5):
        self.hands=self.mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=maxHands,
            model_complexity=1,
            min_detection_confidence=tol1,
            min_tracking_confidence=tol2
        )

    def Marks(self,frame):
        myHands=[]
        frameRGB=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        results=self.hands.process(frameRGB)
        if results.multi_hand_landmarks != None:
            for handLandMarks in results.multi_hand_landmarks:
                myHand=[]
                for landMark in handLandMarks.landmark:
                    myHand.append((int(landMark.x*width),int(landMark.y*height)))
                myHands.append(myHand)
        return myHands

width=1280
height=720
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))

findHands=mpHands(2)
paddleWidth=125
paddleHeight=25
paddleColor=(0,255,0)
ballRadius=15
ballColor=(255,0,0)
xPos=int(width/2)
yPos=int(height/2)
DeltaX=2
DeltaY=2
score=0
lives=5
font=cv2.FONT_HERSHEY_SIMPLEX

while True:
    ignore,  frame = cam.read()
    frame=cv2.resize(frame,(width,height))
    cv2.circle(frame,(xPos,yPos),ballRadius,ballColor,-1)
    cv2.putText(frame,str(score),(25,int(6*paddleHeight)),font,6,paddleColor,5)
    cv2.putText(frame,str(lives),(width-150,int(6*paddleHeight)),font,6,paddleColor,5)
    
    handData=findHands.Marks(frame)
    for hand in handData:
        paddleX = hand[8][0]
        cv2.rectangle(frame,
                      (int(paddleX - paddleWidth/2), 0),
                      (int(paddleX + paddleWidth/2), paddleHeight),
                      paddleColor, -1)

    topEdgeBall = yPos - ballRadius
    bottomEdgeBall = yPos + ballRadius
    leftEdgeBall = xPos - ballRadius
    rightEdgeBall = xPos + ballRadius

    if leftEdgeBall <= 0 or rightEdgeBall >= width:
        DeltaX = -DeltaX
    if bottomEdgeBall >= height:
        DeltaY = -DeltaY

    if topEdgeBall <= paddleHeight:
        for hand in handData:
            paddleX = hand[8][0]
            leftPaddle = paddleX - paddleWidth/2
            rightPaddle = paddleX + paddleWidth/2

            if leftPaddle <= xPos <= rightPaddle:
                DeltaY = -DeltaY
                score = score + 1
                break
        else:
            xPos = int(width/2)
            yPos = int(height/2)
            lives = lives - 1

    xPos = xPos + DeltaX
    yPos = yPos + DeltaY

    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',0,0)

    if lives == 0:
        break

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cam.release()
