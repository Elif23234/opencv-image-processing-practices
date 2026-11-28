import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Orijinalden iki kopya
    frame1 = frame.copy()
    frame2 = frame.copy()

    # Gri versiyonlar
    gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    # 4 farklı pencere
    cv2.imshow("Original 1", frame1)
    cv2.imshow("Original 2", frame2)
    cv2.imshow("Gray 1", gray1)
    cv2.imshow("Gray 2", gray2)
    cv2.moveWindow("Original 1",0,0)
    cv2.moveWindow("Gray 1",640,0)
    cv2.moveWindow("Original 2",0,480)
    cv2.moveWindow("Gray 2",640,480)
    

    
    

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()



