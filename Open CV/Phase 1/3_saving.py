import cv2

image = cv2.imread("Phase 1\python-image.jpeg")

if image is not None:
    success = cv2.imwrite("Phase 1\output_image.jpeg", image)
    if success:
        print("image saved.")
    else:
        print("Error occurred while saving image.")
else:
    print("Could not load image.")