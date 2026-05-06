# Gesture Control

Control your PC with hand gestures via webcam using MediaPipe.

## Requirements

- Python 3.11 or 3.12 (3.13 requires the ctypes patch already applied in this repo)
- Packages: `mediapipe`, `opencv-python`, `pyautogui`

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install mediapipe opencv-python pyautogui
```

## Run

```bash
python main.py
```

Press **ESC** to quit.

## Gestures

| Gesture | Action | Mode |
|---|---|---|
| Thumb Up | Volume up | Continuous |
| Thumb Down | Volume down | Continuous |
| Open Palm | Ctrl+Alt+Tab | Continuous |
| Closed Fist | Play / Pause | One-shot |
| Victory (✌️) | Close tab (Ctrl+W) | One-shot |
| Pointing Up | Enter | One-shot |

**One-shot** — fires once per hold; must release and re-show the gesture to fire again.  
**Continuous** — repeats every 150 ms while the gesture is held.

## Config

Edit `config.py` to tune behaviour:

| Setting | Default | Description |
|---|---|---|
| `MIN_SCORE` | `0.55` | Minimum confidence to accept a gesture |
| `STABLE_FRAMES` | `3` | Frames a gesture must hold before firing |
| `REPEAT_INTERVAL` | `0.15` | Seconds between repeats for continuous gestures |
| `CAMERA_INDEX` | `0` | Webcam index |
