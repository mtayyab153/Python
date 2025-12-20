import cv2

image = cv2.imread("Phase 1\python-image.jpeg")

if image is not None:
    print("Image Loaded Successfully.")
else:
    print("Could not load image.")