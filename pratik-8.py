import cv2

cap = cv2.VideoCapture(0)

width = 640
height = 480

# ROI boyutu
snipH = 120   # Yükseklik
snipW = 180   # Genişlik

# Başlangıç merkezi (ortadan başlat)
boxCR = int(height / 2)   # row (y)
boxCC = int(width / 2)    # col (x)

# Hareket yönü
deltaRow = 1
deltaColumn = 1

while True:
    ret, frame = cap.read()
    if not ret:
        break

    height, width, _ = frame.shape

    # --- FRAME'İ TAMAMEN GRİ YAP ---
    grayFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    grayFrame = cv2.cvtColor(grayFrame, cv2.COLOR_GRAY2BGR)

    # ROI sınırları
    top = int(boxCR - snipH/2)
    bottom = int(boxCR + snipH/2)
    left = int(boxCC - snipW/2)
    right = int(boxCC + snipW/2)

    # ROI'yi alma (RENKLİ ALIYORUZ)
    frameROI = frame[top:bottom, left:right].copy()

    # Renkli ROI'yi gri frame üzerine yapıştır
    grayFrame[top:bottom, left:right] = frameROI

    # Merkez güncelle
    boxCR = boxCR + deltaRow
    boxCC = boxCC + deltaColumn

    # DUVAR ÇARPMALARI
    if (boxCR + snipH/2) >= height:
        deltaRow = -deltaRow

    if (boxCR - snipH/2) <= 0:
        deltaRow = -deltaRow

    if (boxCC + snipW/2) >= width:
        deltaColumn = -deltaColumn

    if (boxCC - snipW/2) <= 0:
        deltaColumn = -deltaColumn

    # ÇIKTI FRAME → gri + renkli ROI
    cv2.imshow("Frame", grayFrame)

    # ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

    # ROI ayrı pencerede renkli görünmesi (senin istediğin)
    cv2.imshow("ROI Color", frameROI)
    cv2.moveWindow("ROI Color", 650, 0)

cap.release()
cv2.destroyAllWindows()


