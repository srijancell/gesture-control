import cv2
import mediapipe as mp
from pynput.mouse import Controller,Button
mouse=Controller()
import math
from screeninfo import get_monitors
monitor=get_monitors()[0]
screen_w=monitor.width
screen_h=monitor.height
smooth_x = screen_w // 2
smooth_y = screen_h // 2
cam=cv2.VideoCapture(1)
hands = mp.solutions.hands.Hands(
    static_image_mode = False,
    max_num_hands = 1,
    min_detection_confidence = 0.5,
    min_tracking_confidence = 0.45)
left = 0.22
right = 0.76

top = 0.18
bottom = 0.70
click_ready=True

mp_draw = mp.solutions.drawing_utils
while True:
    if cam.isOpened():
        success,frame=cam.read()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp.solutions.hands.HAND_CONNECTIONS
                )
                palm = hand_landmarks.landmark[9]
                thumb= hand_landmarks.landmark[4]
                index=hand_landmarks.landmark[8]
                mouse_x = (1 - (palm.x - left) / (right - left)) * screen_w
                mouse_y = ((palm.y - top) / (bottom - top)) * screen_h

                smooth_x = smooth_x + (mouse_x - smooth_x) * 0.15
                smooth_y = smooth_y + (mouse_y - smooth_y) * 0.15

                mouse.position=(int(smooth_x), int(smooth_y))
                distance = math.hypot(
                thumb.x - index.x,
                thumb.y - index.y
                                )
                if distance < 0.03 and click_ready:
                    mouse.click(Button.left)
                if distance>0.05:
                    click_ready=True
        cv2.imshow("i dont like onine on cooked daal",frame)

        c=cv2.waitKey(1)
        if c==ord('q'):
            break
cam.release()
