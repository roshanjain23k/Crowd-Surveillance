import cv2
import numpy as np

img = np.zeros((300,300), dtype=np.uint8)

colored = cv2.applyColorMap(
    img,
    cv2.COLORMAP_JET
)

print("OpenCV Working")