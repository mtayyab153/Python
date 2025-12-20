import cv2

webcam = cv2.VideoCapture(0)

while True:
    ret, frame = webcam.read()

    if not ret:
        print("Could not read frame.")
        break

    cv2.imshow("Webcam Feed ", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quitting...")
        break

webcam.release()
cv2.destroyAllWindows()