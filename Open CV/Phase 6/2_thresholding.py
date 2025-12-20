import cv2

image = cv2.imread("Phase 6\\man.png", cv2.IMREAD_GRAYSCALE)

ret, thresh_img = cv2.threshold(image, 120, 255, cv2.THRESH_BINARY)

cv2.imshow("Original image", image)
cv2.imshow("Thresh image", thresh_img)

cv2.waitKey(0)
cv2.destroyAllWindows()