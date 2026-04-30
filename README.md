# 🧠 Pose Estimation App

A Flask-based web application that detects and visualizes human poses in images and videos using Google's MoveNet model from TensorFlow Hub.

---

## 📋 Table of Contents

1. [Project Overview](#-project-overview)
2. [Features](#-features)
3. [Tech Stack](#-tech-stack)
4. [Project Structure](#-project-structure)
5. [How It Works](#-how-it-works)
6. [Installation](#-installation)
7. [Running the App](#-running-the-app)
8. [Usage Guide](#-usage-guide)
9. [File Size Limits](#-file-size-limits)
10. [Output](#-output)

---

## 🏗️ Project Overview

This application allows users to upload images or videos and automatically detects human poses in them. It uses:

- **MoveNet (Lightning version)** — A fast and accurate pose detection model from TensorFlow Hub
- **OpenCV** — For image/video processing and drawing
- **Flask** — For the web interface

The model detects **17 keypoints** per person (nose, eyes, ears, shoulders, elbows, wrists, hips, knees, ankles) and draws them on the media.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📸 **Image Pose Detection** | Upload an image and get pose keypoints drawn on it |
| 🎥 **Video Pose Detection** | Upload a video and get pose keypoints drawn on every frame |
| 🔄 **Async Video Processing** | Videos are processed in background with progress tracking |
| 📊 **Real-time Progress** | Progress bar shows video processing status |
| 🎨 **Visual Keypoints** | Green circles for keypoints, red lines for connections |
| 📁 **Organized Storage** | Separate folders for uploads and outputs |

---

## 💻 Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Python + Flask |
| **ML Model** | TensorFlow + TensorFlow Hub (MoveNet) |
| **Image Processing** | OpenCV (cv2) |
| **Frontend** | HTML + CSS + JavaScript |
| **Deployment** | Local development server |

---

## 📂 Project Structure

```
pose-estimation-app/
│
├── app.py                    # Main Flask application
│
├── model/
│   └── movenet_model.py      # MoveNet model loading & inference
│
├── static/
│   ├── uploads/              # User uploaded files (images/videos)
│   └── outputs/             # Processed output files
│
├── templates/
│   ├── index.html           # Home page - upload forms
│   ├── processing.html     # Video processing progress page
│   └── result.html          # Results display page
│
└── utils/
    ├── image_processor.py   # Image pose detection logic
    ├── video_processor.py   # Video pose detection logic
    └── pose_utils.py        # Keypoint drawing utilities
```

---

## 🔬 How It Works

### 1. Image Processing Flow

```
User uploads image → app.py receives → image_processor.py processes
    ↓
Resize & pad image to 384x640 → Pass to MoveNet model
    ↓
Get 17 keypoints per person (x, y, confidence)
    ↓
pose_utils.py draws keypoints (green circles) & connections (red lines)
    ↓
Save processed image to static/outputs/
    ↓
Display result page with processed image
```

### 2. Video Processing Flow

```
User uploads video → app.py receives → Create unique job_id
    ↓
Start background thread → video_processor.py processes
    ↓
Read frame by frame → Skip every 3rd frame for speed
    ↓
For each processed frame:
    - Resize to 640x480
    - Run MoveNet detection
    - Draw keypoints & connections
    - Write to output video
    ↓
Update progress dictionary (0-100%)
    ↓
Frontend polls /progress/<job_id> every second
    ↓
When 100% → Redirect to result page
```

### 3. Pose Keypoints Detected

The MoveNet model detects **17 keypoints** for each person:

| # | Keypoint | Description |
|---|----------|-------------|
| 0 | nose | Center of face |
| 1 | left_eye | Left eye |
| 2 | right_eye | Right eye |
| 3 | left_ear | Left ear |
| 4 | right_ear | Right ear |
| 5 | left_shoulder | Left shoulder |
| 6 | right_shoulder | Right shoulder |
| 7 | left_elbow | Left elbow |
| 8 | right_elbow | Right elbow |
| 9 | left_wrist | Left wrist |
| 10 | right_wrist | Right wrist |
| 11 | left_hip | Left hip |
| 12 | right_hip | Right hip |
| 13 | left_knee | Left knee |
| 14 | right_knee | Right knee |
| 15 | left_ankle | Left ankle |
| 16 | right_ankle | Right ankle |

---

## 🛠️ Installation

### Prerequisites

- **Python 3.8+**
- **pip** (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd pose-estimation-app
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install flask opencv-python tensorflow tensorflow-hub
```

> **Note:** TensorFlow may take a few minutes to install as it's a large package (~500MB).

### Step 4: Create Required Folders

The app will automatically create these folders on first run:
- `static/uploads/`
- `static/outputs/`

---

## ▶️ Running the App

### Start the Server

```bash
python app.py
```

You should see output like:

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Access the Application

Open your browser and navigate to:

```
http://127.0.0.1:5000
```

Or simply:

```
http://localhost:5000
```

---

## 📖 Usage Guide

### 1. Upload an Image

1. On the home page, click **"Choose File"** under "Upload Image"
2. Select an image file (JPG, PNG)
3. Click **"Upload Image"**
4. Wait a few seconds for processing
5. View the result with pose keypoints drawn

### 2. Upload a Video

1. On the home page, click **"Choose File"** under "Upload Video"
2. Select a video file (MP4, AVI, MOV)
3. Click **"Upload Video"**
4. You'll be redirected to a processing page
5. Watch the progress bar update in real-time
6. When complete, you'll be redirected to the result page
7. Download the processed video

---

## 📏 File Size Limits

| Media Type | Maximum Size |
|------------|---------------|
| 📸 Image | **5 MB** |
| 🎥 Video | **50 MB** |

> These limits are enforced to prevent server overload and ensure smooth processing.

---

## 📁 Output

### Processed Images
- Saved to: `static/outputs/processed_<filename>.jpg`
- Displayed directly in the result page

### Processed Videos
- Saved to: `static/outputs/<job_id>.mp4`
- Can be downloaded from the result page

---

## 🐛 Troubleshooting

### Issue: TensorFlow not found
```bash
pip install tensorflow
```

### Issue: OpenCV not working
```bash
pip install opencv-python
```

### Issue: Port 5000 already in use
```bash
# Find and kill the process using port 5000
# Or change the port in app.py:
app.run(debug=True, port=5001)
```

### Issue: Model download slow
- The MoveNet model is downloaded from TensorFlow Hub on first run
- Ensure you have a stable internet connection

---

## 📄 License

This project is for educational purposes. MoveNet model is provided by Google under their license terms.

---

## 🙏 Acknowledgments

- [TensorFlow Hub](https://tfhub.dev/google/movenet/multipose/lightning/1) — For the MoveNet model
- [Google](https://www.google.com) — For MoveNet
- [OpenCV](https://opencv.org/) — For image processing