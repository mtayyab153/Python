# load image, convert to gray scale, show image and save image

import cv2

image = cv2.imread("Phase 1\output_image.jpeg")

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("image ", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("Phase 1\output_image_2.jpeg", gray)
else:
    print("Could not load image.")