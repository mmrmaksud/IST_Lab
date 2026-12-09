import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp7.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Gaussian Blur
blurred = cv2.GaussianBlur(image, (5, 5), 0)
# Laplacian of Gaussian (LoG)
laplacian = cv2.Laplacian(blurred, cv2.CV_64F)
laplacian_abs = cv2.convertScaleAbs(laplacian)
# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Edge Detected Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Edge Detected Image", 600, 800)
# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Edge Detected Image", laplacian_abs)
# Save image
cv2.imwrite("laplacian_gaussian_edges.png", laplacian_abs)
print("Edge detected image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()