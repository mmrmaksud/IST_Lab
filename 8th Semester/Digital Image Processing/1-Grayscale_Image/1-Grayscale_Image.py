import cv2
input_image_path = 'input_image_exp1.jpg'
image = cv2.imread(input_image_path, cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Error: Image not found or cannot be opened.")
    exit()
print("Image Loaded Successfully!")
print(f"Image shape: {image.shape}")
print(f"Image data type: {image.dtype}")
cv2.namedWindow("Grayscale Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Grayscale Image", 700, 900)
cv2.imshow("Grayscale Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
output_image_path = 'output_image_exp1.png'
cv2.imwrite(output_image_path, image)
print(f"Image saved successfully as {output_image_path}")