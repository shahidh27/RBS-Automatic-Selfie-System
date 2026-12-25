# 📸 R.B.S Automatic Selfie System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![Version](https://img.shields.io/badge/Version-2.0-orange)
![Status](https://img.shields.io/badge/Status-Development-yellow)

## 🚀 About the Project

R.B.S Automatic Selfie System is a voice-controlled Python application that combines Computer Vision and Speech Recognition to capture selfies automatically using a webcam.

The system detects faces in real time, displays a countdown, captures a selfie and allows the user to preview it before taking the next one.

## ✨ Features

- 🎙️ Voice-controlled selfie capture
- 📷 Automatic webcam activation
- 😊 Real-time face detection
- ⏳ Three-second countdown
- 🖼️ Instant captured photo preview
- 🔄 Voice-controlled retake
- 📸 Multiple selfie capture
- 📁 Automatic local photo storage
- 🔊 Voice feedback
- 🔒 Personal photo privacy through .gitignore

## 🛠️ Technologies Used

- Python
- OpenCV
- Haar Cascade Classifier
- SpeechRecognition
- PyAudio
- pyttsx3
- Multithreading

## ⚙️ How It Works

1. The system listens for the RBS voice command.
2. The user says "Take a selfie".
3. The webcam opens automatically.
4. OpenCV detects the face.
5. A three-second countdown begins.
6. The selfie is captured.
7. The captured photo is displayed.
8. The user can say Next, Retake or Finish.

## 🎤 Voice Commands

| Command | Action |
|---|---|
| RBS | Activate assistant |
| Take a selfie | Open camera |
| Take a photo | Capture selfie |
| Next | Save and take next photo |
| Retake | Capture again |
| Finish | Save and finish session |
| Exit | Stop application |

## 📂 Project Structure

```text
RBS-Automatic-Selfie-System/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── selfies/ (generated locally)
```

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/shahidh27/RBS-Automatic-Selfie-System.git
```

Open the project:

```bash
cd RBS-Automatic-Selfie-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## 📋 Requirements

- Python 3.11
- Webcam
- Microphone
- Internet connection for Google Speech Recognition

## 🔮 Future Improvements

- Offline voice recognition
- Smile detection
- Voice-controlled filters
- Selfie gallery
- Graphical user interface
- Improved voice command handling

## 👨‍💻 Author

**SHAIK SHAHID**

B.Tech – Artificial Intelligence & Data Science

GitHub: [shahidh27](https://github.com/shahidh27)
---
