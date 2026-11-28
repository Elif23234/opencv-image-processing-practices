import cv2
import numpy as np

# -----------------------------
# 1) HUE SABİT (S ve V değişir)
# -----------------------------
hsv_hue_fixed = np.zeros((256, 256, 3), dtype=np.uint8)
H = 60  # sabit hue

for y in range(256):
    for x in range(256):
        hsv_hue_fixed[y, x, 0] = H
        hsv_hue_fixed[y, x, 1] = x
        hsv_hue_fixed[y, x, 2] = 255 - y

bgr_hue_fixed = cv2.cvtColor(hsv_hue_fixed, cv2.COLOR_HSV2BGR)


# ---------------------------------
# 2) SATURATION SABİT (H ve V değişir)
# ---------------------------------
hsv_sat_fixed = np.zeros((256, 180, 3), dtype=np.uint8)
S = 255  # sabit saturation

for y in range(256):
    for x in range(180):
        hsv_sat_fixed[y, x, 0] = x
        hsv_sat_fixed[y, x, 1] = S
        hsv_sat_fixed[y, x, 2] = 255 - y

bgr_sat_fixed = cv2.cvtColor(hsv_sat_fixed, cv2.COLOR_HSV2BGR)


# -------------------------------
# 3) VALUE SABİT (H ve S değişir)
# -------------------------------
hsv_val_fixed = np.zeros((256, 180, 3), dtype=np.uint8)
V = 255  # sabit value

for y in range(256):
    for x in range(180):
        hsv_val_fixed[y, x, 0] = x
        hsv_val_fixed[y, x, 1] = 255 - y
        hsv_val_fixed[y, x, 2] = V

bgr_val_fixed = cv2.cvtColor(hsv_val_fixed, cv2.COLOR_HSV2BGR)


# -----------------------------
# GÖRÜNTÜLERİ GÖSTER
# -----------------------------
cv2.imshow("Hue Sabit (S-V Degisiyor)", bgr_hue_fixed)
cv2.imshow("Saturation Sabit (H-V Degisiyor)", bgr_sat_fixed)
cv2.imshow("Value Sabit (H-S Degisiyor)", bgr_val_fixed)

cv2.waitKey(0)
cv2.destroyAllWindows()
