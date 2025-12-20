import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    flippped_horizontal = cv2.flip(image, 1)
    flippped_vertical = cv2.flip(image, 0)
    flippped_both = cv2.flip(image, -1)
    cv2.imshow("original image", image)
    cv2.imshow("horizontal flipped image", flippped_horizontal)
    cv2.imshow("vertical flipped image", flippped_vertical)
    cv2.imshow("both flipped image", flippped_both)
    cv2.waitKey(0)
    cv2.destroyAllWindows()