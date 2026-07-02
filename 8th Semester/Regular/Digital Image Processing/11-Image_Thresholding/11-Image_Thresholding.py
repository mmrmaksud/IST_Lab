import cv2
# Read grayscale image
image = cv2.imread("input_image_exp11.jpg", cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found!")
    exit()
# Thresholding
_, binary = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)
# Create resizable windows
cv2.namedWindow("Grayscale Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Binary Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Grayscale Image", 600, 600)
cv2.resizeWindow("Binary Image", 600, 600)
# Display images
cv2.imshow("Grayscale Image", image)
cv2.imshow("Binary Image", binary)
# Save binary image
cv2.imwrite("binary_image.png", binary)
print("Binary image saved successfully.")
cv2.waitKey(0)
cv2.destroyAllWindows()