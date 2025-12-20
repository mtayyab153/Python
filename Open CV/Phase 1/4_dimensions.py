import cv2

image = cv2.imread("Phase 1\python-image.jpeg")

if image is not None:
    height, width, channels = image.shape
    print(f"Image dimesions:\n height {height}\n width {width}\n c {channels}")
else:
    print("Could not load image.")