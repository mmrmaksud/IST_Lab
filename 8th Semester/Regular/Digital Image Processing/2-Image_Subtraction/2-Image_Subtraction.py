import cv2
image1 = cv2.imread('image1_exp2.jpg')
image2 = cv2.imread('image2_exp2.jpg')
if image1 is None or image2 is None:
    print("Error: One or both images not found.")
    exit()
image2 = cv2.resize(image2, (image1.shape[1], image1.shape[0]))
subtracted = cv2.subtract(image1, image2)
# Resizable Window
cv2.namedWindow("Image 1", cv2.WINDOW_NORMAL)
cv2.namedWindow("Image 2", cv2.WINDOW_NORMAL)
cv2.namedWindow("Subtracted Image", cv2.WINDOW_NORMAL)
# Window Size
cv2.resizeWindow("Image 1", 600, 800)
cv2.resizeWindow("Image 2", 600, 800)
cv2.resizeWindow("Subtracted Image", 600, 800)
# Show Images
cv2.imshow("Image 1", image1)
cv2.imshow("Image 2", image2)
cv2.imshow("Subtracted Image", subtracted)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite('subtracted_image.jpg', subtracted)