# SILENTSPEAK – Smart Assistive Technology Using AI and IoT for Healthcare and Communication

## 1. Project Overview

SILENTSPEAK is a smart assistive communication system that integrates Artificial Intelligence (AI), Machine Learning (ML), Embedded Systems and Internet of Things (IoT) technologies to improve communication for speech- and hearing-impaired individuals.

The system combines real-time hand gesture recognition with an embedded IoT-based gesture detection module. It converts recognized gestures into meaningful text, speech output and optional cloud-based alerts.

The project aims to provide a portable, intelligent and cost-effective assistive communication solution.

## 2. Problem Statement

Speech- and hearing-impaired individuals face communication difficulties in environments where sign language interpreters are unavailable.

Conventional glove-based systems using flex sensors may experience:

- Sensor drift and calibration errors.
- Mechanical wear over time.
- Non-linear sensor responses.
- Limited adaptability to different users.
- Higher development and maintenance costs.

SILENTSPEAK addresses these challenges through machine learning-based gesture recognition and an IoT-enabled embedded system.

## 3. Project Objectives

- Develop a real-time sign language recognition system using supervised machine learning.
- Extract and preprocess hand gesture features using landmark-based coordinate mapping.
- Design a low-power embedded IoT module for motion-based gesture detection.
- Improve gesture classification accuracy and minimize processing latency.
- Integrate machine learning and embedded IoT modules.
- Develop a communication framework that can support mobile and video conferencing platforms.

## 4. System Architecture

The proposed system consists of two major modules.

### A. Machine Learning Module

The machine learning module performs real-time hand gesture recognition using computer vision.

Technologies:

- Python
- OpenCV
- MediaPipe
- NumPy
- Scikit-learn
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Random Forest Classifier

### B. Embedded and IoT Module

The embedded module detects hand movements using an ADXL345 accelerometer connected to an ESP8266/ESP32 microcontroller.

Technologies and components:

- ADXL345 accelerometer
- ESP8266 / ESP32
- I²C communication
- UART communication
- Wi-Fi
- TCP/IP
- LCD display
- Audio output
- Buzzer
- Blynk IoT platform

## 5. Hardware Requirements

### Machine Learning Module

- Computer / Laptop
- Webcam
- Microphone
- Speaker

### Embedded IoT Module

- ADXL345 3-axis accelerometer
- ESP8266 / ESP32 microcontroller
- LCD display
- Audio module
- Buzzer
- Power supply
- Connecting wires

## 6. Software Requirements

- Python 3.8
- OpenCV
- MediaPipe
- NumPy
- Scikit-learn
- pyttsx3 (Text-to-Speech)
- Visual Studio Code

## 7. Machine Learning Implementation

The machine learning module follows these stages:

### Step 1: Dataset Collection

- Capture hand gesture images using a webcam.
- Use OpenCV for video capture.
- Store gesture samples in separate class directories.

### Step 2: Image Preprocessing

- Read captured frames using OpenCV.
- Convert images from BGR to RGB format.
- Pass the processed images to MediaPipe.

### Step 3: Hand Landmark Detection

- Use MediaPipe Hands for hand detection.
- Identify 21 hand landmark points.
- Extract normalized hand coordinates.

### Step 4: Feature Extraction

- Extract X and Y coordinates from 21 landmarks.
- Generate a 42-dimensional feature vector.
- Normalize the coordinates to improve consistency.

### Step 5: Data Cleaning and Validation

- Remove invalid and inconsistent samples.
- Check missing and non-numeric values.
- Ensure fixed feature dimensions.
- Validate gesture labels.

### Step 6: Model Training

- Use supervised machine learning.
- Split the dataset into 80% training and 20% testing.
- Train the Random Forest Classifier.
- Configure 100 decision trees.

### Step 7: Model Evaluation

- Evaluate the trained model using the test dataset.
- Compare predicted and actual gesture labels.
- Evaluate classification performance on unseen data.

### Step 8: Real-Time Gesture Recognition

- Capture live webcam frames.
- Detect hand landmarks.
- Extract feature vectors.
- Predict gestures using the trained Random Forest model.
- Display the predicted gesture in real time.

## 8. Embedded and IoT Implementation

The embedded module uses an ADXL345 accelerometer to detect hand movement.

### Sensor Layer

The ADXL345 is a 3-axis MEMS accelerometer that measures movement along the X, Y and Z axes.

### Interfacing Layer

The ADXL345 communicates with the ESP8266 through the I²C protocol.

| ADXL345 Pin | ESP8266 Pin | Function     |
| ----------- | ----------- | ------------ |
| VCC         | 3.3V        | Power supply |
| GND         | GND         | Ground       |
| SDA         | GPIO4       | Serial data  |
| SCL         | GPIO5       | Serial clock |

### Processing Layer

- Read acceleration data from the sensor.
- Calibrate and process sensor readings.
- Apply predefined threshold conditions.
- Identify motion patterns.
- Map detected movements to predefined messages.

### IoT Communication Layer

- Wi-Fi connectivity for wireless communication.
- TCP/IP for network communication.
- HTTP/HTTPS and MQTT for cloud communication.
- Blynk platform for IoT-based monitoring and alerts.

## 9. Gesture Recognition and Message Mapping

The embedded module maps predefined motion patterns to messages.

| Gesture condition | Output message              |
| ----------------- | --------------------------- |
| X > 9 and Z < 4   | Emergency! Help needed      |
| X > 6 and Z < -4  | I need food or water        |
| X < -6 and Z > 4  | I need medicine             |
| Z < -7            | Can't understand. Write it! |

These are the example threshold conditions specified in the project design.

## 10. Fall Detection

The system includes motion-based fall detection using the accelerometer.

The proposed detection conditions include:

- Sideways tilt greater than 60°.
- Forward/backward tilt greater than 60°.
- Low acceleration (free fall) below 0.5g.

Detected conditions can trigger an alert through the IoT communication module.

## 11. System Workflow

### Machine Learning Workflow

1. Webcam captures hand gestures.
2. OpenCV processes the image.
3. MediaPipe detects 21 hand landmarks.
4. Feature extraction generates 42-dimensional input.
5. Random Forest predicts the gesture.
6. Predicted gesture is converted into text.
7. Text-to-speech generates audio output.

### Embedded IoT Workflow

1. ADXL345 detects hand movement.
2. Sensor sends acceleration data through I²C.
3. ESP8266 processes the sensor data.
4. Threshold-based pattern recognition identifies gestures.
5. Predefined messages are generated.
6. LCD and audio modules provide output.
7. Wi-Fi enables remote communication and alerts.

## 12. Expected Outputs

- Real-time hand gesture recognition.
- Gesture-to-text conversion.
- Speech output for recognized gestures.
- Motion-based gesture detection.
- Emergency message generation.
- Fall detection and IoT alert transmission.

## 13. Applications

- Assistive communication for speech- and hearing-impaired individuals.
- Healthcare and patient assistance.
- Elderly care and monitoring.
- Emergency alert systems.
- Gesture-based human-machine interaction.

## 14. Future Enhancements

- Expand the gesture recognition dataset.
- Support additional sign language gestures.
- Improve recognition across different users and environments.
- Integrate mobile applications.
- Enhance wireless communication and remote monitoring.
- Improve wearable device portability and power efficiency.

## 15. Conclusion

SILENTSPEAK integrates Artificial Intelligence, Machine Learning and IoT technologies to develop an assistive communication system.

The machine learning module performs hand gesture recognition using landmark-based feature extraction, while the embedded IoT module supports motion-based gesture detection and emergency alert communication.

The integration of gesture recognition, text output, speech output and wireless communication aims to improve accessibility, user independence, safety and real-time interaction for speech- and hearing-impaired individuals.

