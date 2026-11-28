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

    # ROI sınırları (merkezden yukarı-aşağı, sağa-sola 60 birim)
    top = int(boxCR - snipH/2)
    bottom = int(boxCR + snipH/2)
    left = int(boxCC - snipW/2)
    right = int(boxCC + snipW/2)

    # ROI'yi alma (copy ZORUNLU)
    frameROI = frame[top:bottom, left:right].copy()

    # Gri tonlama
    gray = cv2.cvtColor(frameROI, cv2.COLOR_BGR2GRAY)
    frameROI = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # ROI'yi geri yapıştır
    frame[top:bottom, left:right] = frameROI

    # Merkez güncelle
    boxCR = boxCR + deltaRow
    boxCC = boxCC + deltaColumn

    # DUVAR ÇARPMALARI (senin kodunla aynısı)
    # Aşağı çarpma
    if (boxCR + snipH/2) >= height:
        deltaRow = -deltaRow

    # Yukarı çarpma
    if (boxCR - snipH/2) <= 0:
        deltaRow = -deltaRow

    # Sağ çarpma
    if (boxCC + snipW/2) >= width:
        deltaColumn = -deltaColumn

    # Sol çarpma
    if (boxCC - snipW/2) <= 0:
        deltaColumn = -deltaColumn

    cv2.imshow("Frame", frame)

    # ESC ile çıkış
    if cv2.waitKey(1) & 0xFF == 27:
        break
    cv2.imshow("ROI Color", frameROI)             # Sadece renkli ROI (senin istediğin)
    cv2.moveWindow("ROI Color", 650, 0)
cap.release()
cv2.destroyAllWindows() 