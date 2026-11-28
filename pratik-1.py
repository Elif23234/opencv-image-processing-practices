import cv2

rows = int(input("How Many Rows? "))
columns = int(input("How Many Columns? "))

height = 960
width = 1080

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # resize tuple olmalı
    frame = cv2.resize(frame, (int(width/columns), int(height/rows)))

    for i in range(rows):
        for j in range(columns):

            winName = "window" + str(i) + str(j)
            if (i+j) % 2 == 0 :
                 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                 winName = "gray" + str(i) + str(j)
                 cv2.imshow(winName, gray)
            else:
                blur = cv2.blur(frame, (15, 15))
                winName = "blur" + str(i) + str(j)
                cv2.imshow(winName, blur)

            cv2.moveWindow(winName,
                           int(width/columns) * j,
                           int(height/rows) * i)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

