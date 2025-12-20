import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    resized_image = cv2.resize(image, (300, 300))
    cv2.imshow("orginal image", image)
    cv2.imshow("resized image", resized_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()