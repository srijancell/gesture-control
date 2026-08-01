
# Gesture Control(YES I DiD USE AI TO WRITE THIS README CUZ I DONT GIVE A DAMN)

Gesture Control is a Python project that allows you to control your computer using hand gestures and a webcam.

The project uses OpenCV and MediaPipe to detect hand landmarks in real time and converts them into mouse actions such as cursor movement and clicking.

## Features

- Real-time cursor movement
- Pinch-to-click gesture
- Cursor smoothing
- Custom screen mapping
- Webcam-based hand tracking

## Technologies

- Python
- OpenCV
- MediaPipe
- PyAutoGUI

## How It Works

1. Capture video from a webcam.
2. Detect hand landmarks using MediaPipe.
3. Track the palm position.
4. Map hand coordinates to the screen.
5. Smooth cursor movement to reduce jitter.
6. Detect thumb–index finger pinch for mouse clicks.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/gesture-control.git
cd gesture-control
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Requirements

- opencv-python
- mediapipe
- pyautogui

## Future Improvements

- Right-click gesture
- Drag and drop
- Scroll gesture
- Automatic calibration
- Adjustable sensitivity
- Additional custom gestures

## License

MIT License
