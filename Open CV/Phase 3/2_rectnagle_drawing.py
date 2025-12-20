import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    pt1 = (50, 50)
    pt2 = (250, 200)
    color = (0, 0, 255)
    thickness = 3
    cv2.rectangle(image, pt1, pt2, color, thickness)
    cv2.imshow("modified image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()