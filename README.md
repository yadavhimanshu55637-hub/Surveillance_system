AI Surveillance System Using Computer Vision
📌 Project Overview

The AI Surveillance System is a real-time computer vision application designed to monitor an environment using a webcam or CCTV feed. It uses Artificial Intelligence and Machine Learning techniques to detect, recognize, and track individuals while maintaining a database of registered faces.

The system enhances traditional surveillance by automatically identifying known individuals and alerting users when unknown persons are detected. It can be used in homes, offices, schools, laboratories, and other secure environments.

🎯 Objectives
Detect human faces in real time.
Recognize registered individuals using face recognition.
Identify unknown persons entering the monitored area.
Track people continuously in a live video stream.
Store registered faces for future recognition.
Improve security through automated monitoring.
✨ Features
Real-time webcam surveillance
Face detection using OpenCV
Face recognition using the Face Recognition library
Register new users into the database
Unknown person detection
Live face tracking
Automatic labeling of recognized individuals
Simple and user-friendly interface
Easy to extend with additional AI features
🛠 Technologies Used
Python 3.11
OpenCV
face_recognition
NumPy
dlib
OS Module
Pickle
Webcam/CCTV Camera
📂 Project Structure
AI-Surveillance-System/
│
├── dataset/
│   ├── Himanshu/
│   ├── Person2/
│   └── ...
│
├── encodings/
│   └── faces.pkl
│
├── register_face.py
├── encode_faces.py
├── surveillance.py
├── requirements.txt
├── README.md
└── Images/
⚙️ Working Process
Step 1 – Register Faces

Run the registration script.

python register_face.py

Capture multiple images of each person.

Step 2 – Generate Face Encodings
python encode_faces.py

The program converts registered images into numerical face embeddings and stores them for recognition.

Step 3 – Start Surveillance
python surveillance.py

The webcam starts monitoring the surroundings.

The system will:

Detect faces
Compare detected faces with stored encodings
Display the person's name if recognized
Label unregistered faces as Unknown
🧠 Machine Learning Concepts Used
Computer Vision
Face Detection
Face Recognition
Feature Extraction
Euclidean Distance Matching
Image Processing
📊 Workflow
Camera
    ↓
Capture Video Frames
    ↓
Face Detection
    ↓
Face Encoding
    ↓
Compare with Database
      ↓
 ┌───────────────┐
 │ Match Found?  │
 └──────┬────────┘
        │
  Yes   │   No
        │
Recognized   Unknown
        │
Display Result
        │
Continue Monitoring
🚀 Future Enhancements
Person tracking with YOLOv11
Intruder alert notifications
Email and SMS alerts
WhatsApp notifications
Live CCTV support
Crowd counting
Weapon detection
Fire and smoke detection
Emotion recognition
Attendance management
Cloud database integration
Mobile application support
Multi-camera surveillance
Automatic event recording
💻 Installation

Clone the repository:

git clone https://github.com/your-username/AI-Surveillance-System.git

Move into the project folder:

cd AI-Surveillance-System

Install dependencies:

pip install -r requirements.txt

Run the application:

python surveillance.py
📸 Sample Output
Face detected with bounding box
Name displayed above recognized face
Unknown individuals labeled as Unknown
Continuous real-time monitoring
📈 Applications
Smart Home Security
Office Surveillance
School and College Monitoring
Laboratory Security
Hospital Security
Industrial Monitoring
Retail Store Surveillance
Hostel Monitoring
Restricted Area Access Control
🔮 Future Scope

This project can be upgraded into a complete AI-powered surveillance platform by integrating deep learning object detection, cloud computing, IoT devices, edge AI hardware, and intelligent alert systems. It can support real-time monitoring across multiple cameras with analytics, making it suitable for enterprise and smart-city security solutions.

👨‍💻 Author

Himanshu Yadav

B.Tech (CSE - Artificial Intelligence & Machine Learning)

ITS Engineering College, Greater Noida

📜 License

This project is intended for educational and research purposes. You are free to modify and improve it for personal or academic use while complying with the licenses of the third-party libraries used.
