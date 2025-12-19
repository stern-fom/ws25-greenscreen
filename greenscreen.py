import cv2
import numpy as np

if __name__ == '__main__':
    cap = cv2.VideoCapture(0)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    backgound_video = cv2.VideoCapture("50783-461662742_small.mp4")

    while(True):
        ret_video, background_image = backgound_video.read()
        if not ret_video:
            backgound_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        ret, frame = cap.read()

        background_image = cv2.resize(background_image, (width, height))

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        lower_red = np.array([35, 50, 40])
        upper_red = np.array([85, 255, 255])
        mask = cv2.inRange(hsv, lower_red, upper_red)

        frame[mask > 0] = background_image[mask > 0]

        cv2.imshow('frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()