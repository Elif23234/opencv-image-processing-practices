import cv2
import numpy as np

squareSize = 800 // 4


color1=(0,0,255)
color2=(0,255,0)
color3=(255,0,0)
color4=(0,255,255)

while True:
    frame = np.zeros((800,800,3), dtype=np.uint8)
    nowcolor=color1
    for row in range(4):
        nowcolor=color1
        for column  in range(4) :
            y1 = row * squareSize
            y2 = (row+1) * squareSize
            x1 = column * squareSize
            x2 = (column+1) * squareSize
            
            frame[y1:y2, x1:x2] = nowcolor
            if nowcolor==color1:
                nowcolor=color2 
            elif nowcolor==color2:
                nowcolor=color3
            elif nowcolor==color3:
                nowcolor=color4
            
            
            
    if nowcolor==color1:
                nowcolor=color2
    elif nowcolor==color2:
                nowcolor=color3
    else:nowcolor=color4
    
    cv2.imshow("Renkler", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()