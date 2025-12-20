import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    color = (255, 0, 0)
    cv2.putText(image, "Hello Python", (50, 300), cv2.FONT_HERSHEY_COMPLEX, 1.2, (0, 255, 255), 2)
    cv2.imshow("adding text on image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()