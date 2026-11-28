import cv2

# Global değişkenler
xPos, yPos = 0, 0
evt = -1
color = (0, 0, 255)   # Varsayılan kırmızı

def mouseClick(event, x, y, flags, params):
    global xPos, yPos, evt, color

    # Sol tık
    if event == cv2.EVENT_LBUTTONDOWN:
        evt = event
        xPos, yPos = x, y
        color = (0, 0, 255)   # Kırmızı
        print("Left Click:", xPos, yPos)

    # Sağ tık
    if event == cv2.EVENT_RBUTTONDOWN:
        evt = event
        xPos, yPos = x, y
        color = (255, 0, 0)   # Mavi
        print("Right Click:", xPos, yPos)

    # Orta tık (tekerlek)
    if event == cv2.EVENT_MBUTTONDOWN:
        evt = event
        xPos, yPos = x, y
        color = (0, 255, 0)   # Yeşil
        print("Middle Click:", xPos, yPos)


# Kamerayı aç
cap = cv2.VideoCapture(0)

cv2.namedWindow("MyVideo")
cv2.setMouseCallback("MyVideo", mouseClick)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Eğer bir tıklama olduysa
    if evt != -1:
        # Tıklanan noktaya daire çiz
        cv2.circle(frame, (xPos, yPos), 15, color, 1)

        # Koordinatları yaz
        cv2.putText(frame, f"({xPos}, {yPos})",
                    (xPos + 10, yPos - 10 ),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255, 255, 255), 2)

    cv2.imshow("MyVideo", frame)

    # ESC ile çık
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
