import cv2
import numpy as np
# Read grayscale image
image = cv2.imread("input_image_exp5.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Log Transformation
c_log = 255 / np.log(256)
log_transformed = c_log * np.log(1 + image.astype(np.float32))
log_transformed = np.clip(log_transformed, 0, 255).astype(np.uint8)
# Power-Law (Gamma) Transformation
gamma = 0.7
c_gamma = 255 / (255 ** gamma)
power_law_transformed = c_gamma * (image.astype(np.float32) ** gamma)
power_law_transformed = np.clip(power_law_transformed, 0, 255).astype(np.uint8)
# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Log Transformation", cv2.WINDOW_NORMAL)
cv2.namedWindow("Power-Law Transformation", cv2.WINDOW_NORMAL)
# Resize windows
cv2.resizeWindow("Original Image", 600, 800)
cv2.resizeWindow("Log Transformation", 600, 800)
cv2.resizeWindow("Power-Law Transformation", 600, 800)
# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Log Transformation", log_transformed)
cv2.imshow("Power-Law Transformation", power_law_transformed)
# Save images
cv2.imwrite("log_transformed.png", log_transformed)
cv2.imwrite("powerlaw_transformed.png", power_law_transformed)
print("Log transformed image saved successfully.")
print("Power-law transformed image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()