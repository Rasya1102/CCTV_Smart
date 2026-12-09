# 🎥 CCTV Smart — AI-Powered Smart Surveillance

A lightweight smart surveillance system built with Python, OpenCV, and YOLOv8. This project explores how computer vision and object detection can be combined to create a simple AI-powered CCTV application.

## About the Project

CCTV Smart is a personal mini-project developed as a way to explore Python programming, computer vision, and artificial intelligence.

The idea is simple: build a CCTV system that can monitor a live camera feed, detect motion, recognize people, and automatically record important security events.

This is an experimental project created during my free time for learning and exploration. It is not intended to be a production-ready security system.

## Features

- **Live Camera Monitoring** — Captures and displays real-time video from a webcam.
- **Motion Detection** — Uses OpenCV Background Subtraction (MOG2) to identify movement.
- **Human Detection** — Uses YOLOv8 Nano to detect people in the camera feed.
- **Smart Detection Pipeline** — Runs human detection only when motion is detected to reduce unnecessary processing.
- **Automatic Evidence Capture** — Saves screenshots when a person is detected.
- **Detection Cooldown** — Implements a 10-second cooldown to prevent excessive screenshot generation.
- **Security Event Logging** — Records important events in a CSV file for activity tracking.
- **Visual Detection Feedback** — Displays bounding boxes, confidence scores, and real-time monitoring status.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| OpenCV | Camera access, video processing, and motion detection |
| YOLOv8n | Real-time human detection |
| Ultralytics | YOLO model integration |
| CSV | Security event logging |

## How It Works

The application follows a simple computer vision pipeline:

1. **Camera Initialization** — Connects to the webcam and starts capturing video frames.
2. **Motion Detection** — Analyzes frames using MOG2 to identify significant movement.
3. **Human Detection** — When motion is detected, YOLOv8n processes the frame to identify people.
4. **Evidence Capture** — When a person is detected, the system automatically saves an image containing the detection results.
5. **Event Logging** — Records security events with timestamps in a CSV file.
6. **Live Visualization** — Displays detection results, bounding boxes, confidence scores, and system status.

### Detection Status

The application provides real-time status indicators:

- `MONITORING` — Waiting for movement.
- `MOTION DETECTED` — Movement has been identified.
- `PERSON DETECTED` — A person has been detected by YOLOv8.

## Project Structure

```text
CCTV_Smart/
│
├── assets/                  # Project assets
├── modules/
│   ├── __init__.py
│   ├── camera.py            # Webcam management
│   ├── motion_detector.py   # Motion detection logic
│   ├── human_detector.py    # YOLOv8 inference
│   ├── evidence_manager.py  # Automatic screenshot capture
│   ├── security_logger.py   # CSV event logging
│   └── ui.py                # Detection visualization
│
├── logs/                    # Generated security logs
├── screenshots/             # Captured detection evidence
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── yolov8n.pt                # YOLOv8 Nano model weights
└── README.md
```

Generated files such as logs and screenshots are created automatically when the application runs.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CCTV_Smart.git
cd CCTV_Smart
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python main.py
```

### 6. Exit the Application

Press `Q` on the video window to stop the monitoring process.

## Output

The application automatically generates two types of output:

- **Screenshots:** Images captured when a person is detected.
- **Security Logs:** CSV records containing events such as:
  - `CAMERA_STARTED`
  - `CAMERA_STOPPED`
  - `PERSON_DETECTED`
  - `EVIDENCE_SAVED`

Both output directories are generated automatically when needed.

## Project Notes

- A working webcam or camera is required.
- YOLOv8n is used for human detection.
- Detection performance depends on camera quality and available hardware.
- Motion detection is used as a preliminary filter before running human detection.
- This project is intended for educational and experimental purposes.

## Future Improvements

Some ideas for further development include:

- More advanced object detection.
- Improved detection accuracy.
- Camera configuration options.
- Better monitoring interface.
- Additional security event features.

## Author

Developed as a personal learning project while exploring Python, Computer Vision, and AI.

**A small experiment, built out of curiosity and a passion for technology.**