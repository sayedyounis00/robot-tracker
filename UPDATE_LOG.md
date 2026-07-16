# Project Update Log

This document tracks the progress, updates, and features added to the project over time. We will append new updates to the top of this list.

## [2026-07-16] - Initial Hand Detection Setup
*   **Core Feature**: Created `hand_direction.py` to calculate and display the pointing direction of a user's hand (Up, Down, Left, Right).
*   **AI Integration**: Implemented Google's `mediapipe` for 3D hand joint tracking and `cv2` (OpenCV) for capturing the live camera feed and drawing the UI.
*   **Architecture**: Structured the code strictly following the **MVVM** (Model-View-ViewModel) design pattern to separate AI logic from the UI.
*   **Documentation**: Added line-by-line comments for the imported libraries to explain their exact purpose in the script.
*   **Dependencies**: Created `requirements.txt` to track required versions of OpenCV and MediaPipe.
*   **Environment**: Established `conda` as the default package manager going forward.
