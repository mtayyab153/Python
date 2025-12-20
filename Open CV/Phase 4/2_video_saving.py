import cv2

webcam = cv2.VideoCapture(0)

frame_width = int(webcam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(webcam.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')
recorder = cv2.VideoWriter("my_video_1.avi", codec, 20, (frame_width, frame_height))

while True:
    success, image = webcam.read()

    if not success:
        break

    recorder.write(image)
    cv2.imshow("Recording live ", image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quitting...")
        break

webcam.release()
recorder.release()