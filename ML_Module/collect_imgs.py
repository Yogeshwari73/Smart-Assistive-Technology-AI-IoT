import os
import cv2
DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)
dataset_size = 5
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Webcam not detected")
    exit()
for j in range(23, 24):
    class_dir = os.path.join(DATA_DIR, str(j))
    if not os.path.exists(class_dir):
        os.makedirs(class_dir)
    print('Collecting data for class {}'.format(j))
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        cv2.putText(frame, 'Press "Q" to start', (100, 50),
        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        cv2.imshow('frame', frame)
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        if not ret:
            continue
        cv2.imshow('frame', frame)
        cv2.imwrite(os.path.join(class_dir, f'{counter}.jpg'), frame)
        counter += 1
cap.release()
cv2.destroyAllWindows()