import cv2
import numpy as np

boardSize = int(input("Tahta boyutu kaç piksel olsun? (ör: 800): "))
numSquares = int(input("Kaç kare olsun? (ör: 8): "))

squareSize = boardSize // numSquares

# Siyah ve beyaz renkler
darkColor = (0, 0, 0)
lightColor = (255, 255, 255)

while True:
    # Sıfırdan boş bir görüntü oluştur
    frame = np.zeros((boardSize, boardSize, 3), dtype=np.uint8)

    nowColor = darkColor  # İlk kare siyah olsun

    for row in range(numSquares):
        for column  in range(numSquares) :

            # ROI (bölge seçimi)
            y1 = row * squareSize
            y2 = (row + 1) * squareSize
            x1 = column * squareSize
            x2 = (column + 1) * squareSize

            frame[y1:y2, x1:x2] = nowColor

            # Kare bitince rengi değiştir
            if nowColor == darkColor:
                nowColor = lightColor
            else:
                nowColor = darkColor

        # Satır bitince tekrar renk değiştir ki dama deseni olsun
        if nowColor == darkColor:
            nowColor = lightColor
        else:
            nowColor = darkColor

    cv2.imshow("Dama Tahtası", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()

