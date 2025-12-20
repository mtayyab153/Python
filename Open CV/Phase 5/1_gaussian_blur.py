import cv2

image = cv2.imread("Phase 5\\nice.jpg")

blurred_image = cv2.GaussianBlur(image, (7,7), 3)

cv2.imshow("Original image", image)
cv2.imshow("Blurred image", blurred_image)

cv2.waitKey(0)
cv2.destroyAllWindows()