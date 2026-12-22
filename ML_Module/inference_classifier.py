import pickle
import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import time
model_dict = pickle.load(open('./model.p', 'rb'))
model = model_dict['model']
cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)
labels_dict = {0:'A',1:'B',2:'C',3:'H',4:'E',5:'L',6:'O',7:'I',8:'S'}
current_word = []
last_letter = None
detection_delay = 1
while True:
    data_aux = []
    x_ = []
    y_ = []
    ret, frame = cap.read()
    if not ret:
        continue
frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            for lm in hand_landmarks.landmark:
                x_.append(lm.x)
                y_.append(lm.y)
            for lm in hand_landmarks.landmark:
                data_aux.append(lm.x - min(x_))
                data_aux.append(lm.y - min(y_))
prediction = model.predict([np.asarray(data_aux)])
        letter = labels_dict[int(prediction[0])]
        if letter != last_letter:
            current_word.append(letter)
            last_letter = letter
        cv2.putText(frame, ''.join(current_word), (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
