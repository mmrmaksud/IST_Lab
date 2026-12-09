import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp4.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Digital Negative
negative_image = 255 - image
# Nth Root Transformation
n = 3
c = 255 / (255 ** (1 / n))
nth_root_image = c * (image.astype(np.float32) ** (1 / n))
nth_root_image = np.clip(nth_root_image, 0, 255).astype(np.uint8)
# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Digital Negative Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Nth Root Image", cv2.WINDOW_NORMAL)
# Resize windows
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Digital Negative Image", 600, 800)
cv2.resizeWindow("Nth Root Image", 600, 800)
# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Digital Negative Image", negative_image)
cv2.imshow("Nth Root Image", nth_root_image)
# Save images
cv2.imwrite("negative_image.png", negative_image)
cv2.imwrite("nth_root_image.png", nth_root_image)
print("Digital Negative Image saved successfully.")
print("Nth Root Image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()