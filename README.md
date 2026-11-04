# 🤖 Robot Tracker (Hand Gesture Direction Detection)

A real-time computer vision application that detects hand landmarks and predicts pointing directions (Up, Down, Left, Right) to steer robots and interactive interfaces. Built with **Python**, **OpenCV**, and **Google MediaPipe**, structured using the **MVVM** (Model-View-ViewModel) architectural pattern.

---

## 🌟 Key Features

- **Real-Time Hand Landmark Tracking**: Utilizes Google MediaPipe Hands for high-precision 3D joint landmark detection.
- **Directional Vector Calculation**: Determines 4-way pointing direction (Up, Down, Left, Right) based on wrist-to-fingertip vector analysis.
- **MVVM Architecture**: Clean separation between AI inference (Model), state processing (ViewModel), and OpenCV rendering (View).
- **Interactive Visual Overlay**: Real-time bounding overlays, joint skeleton drawing, and live directional HUD display.

---

## 🛠️ Tech Stack & Requirements

- **Python 3.9+**
- **OpenCV (`opencv-python >= 4.8.0`)**
- **Google MediaPipe (`mediapipe >= 0.10.9`)**

---

## 📂 Project Structure

```text
robot-tracker/
├── hand_direction.py      # Core script containing MVVM classes & OpenCV camera loop
├── requirements.txt       # Project dependencies
├── how_to_run.txt         # Quickstart execution steps
└── UPDATE_LOG.md          # Chronological update and development changelog
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sayedyounis00/robot-tracker.git
cd robot-tracker
```

### 2. Setup Virtual Environment

Using Conda:

```bash
conda create -n robot_env python=3.10 -y
conda activate robot_env
pip install -r requirements.txt
```

Or using standard Python `venv`:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python hand_direction.py
```

Press `q` on the webcam window to exit.

---

## 📄 License

This project is licensed under the MIT License.
