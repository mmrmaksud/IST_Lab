import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp9.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Add Gaussian Noise
noise = np.random.normal(0, 25, image.shape).astype(np.float32)
noisy = image.astype(np.float32) + noise
noisy = np.clip(noisy, 0, 255).astype(np.uint8)
# Apply Mean (Spatial) Filter
filtered = cv2.blur(noisy, (5, 5))
# Create resizable windows
cv2.namedWindow("Noisy Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noise Removed Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Noisy Image", 500, 500)
cv2.resizeWindow("Noise Removed Image", 500, 500)
# Display images
cv2.imshow("Noisy Image", noisy)
cv2.imshow("Noise Removed Image", filtered)
# Save images
cv2.imwrite("noisy_image.png", noisy)
cv2.imwrite("filtered_image.png", filtered)
print("Noisy image saved successfully.")
print("Filtered image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()