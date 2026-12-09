import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp8.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Sobel Edge Detection
sobel_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
sobel_magnitude = cv2.magnitude(sobel_x, sobel_y)
sobel_edges = cv2.convertScaleAbs(sobel_magnitude)
# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Sobel Edge Detected Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Sobel Edge Detected Image", 600, 800)
# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Sobel Edge Detected Image", sobel_edges)
# Save image
cv2.imwrite("sobel_edges.png", sobel_edges)
print("Sobel edge detected image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()