import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp10.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Copy original image
noisy = image.copy()
# Probability of Salt & Pepper Noise
prob = 0.02
# Add Salt Noise (White Pixels)
white_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[white_mask] = 255
# Add Pepper Noise (Black Pixels)
black_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[black_mask] = 0
# Apply Median Filter
filtered = cv2.medianBlur(noisy, 5)
# Create resizable windows
cv2.namedWindow("Noisy Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noise Removed Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Noisy Image", 800, 500)
cv2.resizeWindow("Noise Removed Image", 800, 500)
# Display images
cv2.imshow("Noisy Image", noisy)
cv2.imshow("Noise Removed Image", filtered)
# Save images
cv2.imwrite("salt_pepper_noisy.png", noisy)
cv2.imwrite("median_filtered.png", filtered)
print("Salt & Pepper noisy image saved successfully.")
print("Median filtered image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()