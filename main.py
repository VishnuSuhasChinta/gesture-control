import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time
from config import MIN_SCORE, STABLE_FRAMES, REPEAT_INTERVAL, CAMERA_INDEX, MODEL_PATH
from gesture_actions import dispatch, CONTINUOUS_GESTURES

# ── Setup recognizer ──────────────────────────────────────────────
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = vision.GestureRecognizer
GestureRecognizerOptions = vision.GestureRecognizerOptions
VisionRunningMode = vision.RunningMode

options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.IMAGE,
)

# ── Debounce state ────────────────────────────────────────────────
last_label       = None
stable_count     = 0
fired            = False   # one-shot lock; cleared on gesture change/disappear
last_repeat_time = 0.0     # continuous: timestamp of last fire

# ── Main loop ─────────────────────────────────────────────────────
cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)  # CAP_DSHOW = Windows fix

try:
    with GestureRecognizer.create_from_options(options) as recognizer:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)  # mirror for usability
            rgb   = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            result = recognizer.recognize(mp_image)

            label = ""
            score = 0.0

            if result.gestures:
                top = result.gestures[0][0]
                label = top.category_name
                score = top.score

            # ── Debounce logic ────────────────────────────────────────
            if not label or label in {"None", "Unknown"} or score < MIN_SCORE:
                stable_count     = 0
                fired            = False
                last_repeat_time = 0.0
            elif label != last_label:
                last_label       = label
                stable_count     = 1
                fired            = False
                last_repeat_time = 0.0
                print(f"[DETECT] {label} ({score:.2f})")
            else:
                stable_count += 1

            if stable_count >= STABLE_FRAMES:
                if label in CONTINUOUS_GESTURES:
                    now = time.time()
                    if now - last_repeat_time >= REPEAT_INTERVAL:
                        dispatch(label)
                        last_repeat_time = now
                elif not fired:
                    dispatch(label)
                    fired = True

            # ── UI overlay ────────────────────────────────────────────
            display = f"{label} ({score:.0%})" if label else "No gesture"
            color   = (0, 255, 0) if stable_count >= STABLE_FRAMES else (200, 200, 200)
            cv2.putText(frame, display, (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.1, color, 2)
            cv2.putText(frame, f"stable: {stable_count}/{STABLE_FRAMES}", (10, 75),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (180, 180, 180), 1)

            cv2.imshow('Gesture Control', frame)
            if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
                break
finally:
    cap.release()
    cv2.destroyAllWindows()
