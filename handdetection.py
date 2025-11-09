

import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands()  


cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break


    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


    result = hands.process(rgb_frame)

   
    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

   
    cv2.imshow("Hand Detection", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break


cap.release()
cv2.destroyAllWindows()
