import cv2
import numpy as np
image = cv2.imread("input_image_exp3.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Add Gaussian Noise
noise = np.random.normal(0, 30, image.shape).astype(np.float32)
noisy_image = image.astype(np.float32) + noise
noisy_image = np.clip(noisy_image, 0, 255).astype(np.uint8)
# Display windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noisy Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Noisy Image", 600, 800)
cv2.imshow("Original Image", image)
cv2.imshow("Noisy Image", noisy_image)
cv2.waitKey(0)
# Save image BEFORE destroying windows
saved = cv2.imwrite("noisy_image.png", noisy_image)
if saved:
    print("Noisy image saved successfully.")
else:
    print("Failed to save image.")
cv2.destroyAllWindows()