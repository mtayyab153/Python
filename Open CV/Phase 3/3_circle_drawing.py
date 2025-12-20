import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    color = (255, 0, 0)
    cv2.circle(image, (150, 150), 50, color, -1)
    cv2.imshow("modified image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()