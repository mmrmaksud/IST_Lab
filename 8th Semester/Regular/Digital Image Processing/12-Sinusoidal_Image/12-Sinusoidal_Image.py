import cv2
import numpy as np
# Image size
rows, cols = 100, 200
# Create x and y coordinates
x = np.arange(cols)
y = np.arange(rows)
X, Y = np.meshgrid(x, y)
# Frequency
freq = 10
# Generate Sinusoidal Image
sinusoid = 127.5 + 127.5 * np.sin(2 * np.pi * freq * (X + Y) / cols)
sinusoid = sinusoid.astype(np.uint8)
# Create resizable window
cv2.namedWindow("Sinusoidal Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Sinusoidal Image", 800, 400)
# Display image
cv2.imshow("Sinusoidal Image", sinusoid)
# Save image
cv2.imwrite("sinusoidal_image.png", sinusoid)
print("Sinusoidal image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()