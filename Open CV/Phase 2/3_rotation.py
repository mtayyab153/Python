import cv2

image = cv2.imread("Phase 2\python-image.jpeg")

if image is None:
    print("image not loaded.")
else:
    h, w = image.shape[:2]
    center = (w//2, h//2)
    M = cv2.getRotationMatrix2D(center, 90, 1.0)
    rotated_image = cv2.warpAffine(image, M, (w, h))
    cv2.imshow("original image", image)
    cv2.imshow("rotated image", rotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()