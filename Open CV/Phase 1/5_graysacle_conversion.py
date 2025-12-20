import cv2

image = cv2.imread("Phase 1\python-image.jpeg")

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("image showing ", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Could not load image.")