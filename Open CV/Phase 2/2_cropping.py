import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    cropped_image = image[10:500, 50:150]
    cv2.imshow("orginal image", image)
    cv2.imshow("cropped image", cropped_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()