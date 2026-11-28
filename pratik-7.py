import cv2

# Kamera ayarı
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # --- ROI AYARLARI ---
    y1, y2 = 150, 210
    x1, x2 = 250, 390

    # ORİJİNAL RENKLİ ROI (dokunmuyoruz)
    roi_color = frame[y1:y2, x1:x2].copy()

    # GRİ ROI (sadece işleme için)
    roi_gray = cv2.cvtColor(roi_color, cv2.COLOR_BGR2GRAY)
    roi_gray_bgr = cv2.cvtColor(roi_gray, cv2.COLOR_GRAY2BGR)

    # Gri ROI’yi geri frame’e yapıştır
    frame[y1:y2, x1:x2] = roi_gray_bgr

    # --- PENCERE GÖSTERİMLERİ ---
    cv2.imshow("Frame (ROI gri)", frame)           # Ana görüntü (gri ROI)
    cv2.moveWindow("Frame (ROI gri)", 0, 0)

    cv2.imshow("ROI Gray", roi_gray_bgr)           # Sadece gri ROI
    cv2.moveWindow("ROI Gray", 650, 90)

    cv2.imshow("ROI Color", roi_color)             # Sadece renkli ROI (senin istediğin)
    cv2.moveWindow("ROI Color", 650, 0)
    
    cv2.imshow("ROI Gray1", roi_gray_bgr)           # Sadece gri ROI
    cv2.moveWindow("ROI Gray1", 650, 180)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()


