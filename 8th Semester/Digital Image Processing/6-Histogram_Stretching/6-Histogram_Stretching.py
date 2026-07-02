import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("low_contrast_image_exp6.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Histogram Stretching
r_min = np.min(image)
r_max = np.max(image)
stretched = ((image - r_min) / (r_max - r_min)) * 255
stretched = np.clip(stretched, 110, 255).astype(np.uint8)
# Histogram Equalization
equalized = cv2.equalizeHist(image)
# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Histogram Stretched", cv2.WINDOW_NORMAL)
cv2.namedWindow("Histogram Equalized", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Histogram Stretched", 600, 800)
cv2.resizeWindow("Histogram Equalized", 600, 800)
# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Histogram Stretched", stretched)
cv2.imshow("Histogram Equalized", equalized)
# Save images
cv2.imwrite("stretched_image.png", stretched)
cv2.imwrite("equalized_image.png", equalized)
print("Histogram Stretching saved successfully.")
print("Histogram Equalization saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()