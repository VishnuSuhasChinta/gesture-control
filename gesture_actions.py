import pyautogui

pyautogui.FAILSAFE = False

# ── Actions ───────────────────────────────────────────────────────
def action_thumb_up():
    pyautogui.press('volumeup')

def action_thumb_down():
    pyautogui.press('volumedown')

def action_victory():
    pyautogui.hotkey('ctrl', 'w')

def action_closed_fist():
    pyautogui.press('playpause')

def action_open_palm():
    pyautogui.hotkey('ctrl', 'alt', 'tab')

def action_pointing_up():
    pyautogui.press('enter')

# ── Registry ──────────────────────────────────────────────────────
# Keys must match exactly what the model prints (run once to verify)
GESTURE_ACTIONS = {
    "Thumb_Up":    action_thumb_up,
    "Thumb_Down":  action_thumb_down,
    "Victory":     action_victory,
    "Closed_Fist": action_closed_fist,
    "Open_Palm":   action_open_palm,
    "Pointing_Up": action_pointing_up,
}

# Gestures in this set repeat continuously while held; all others fire once per hold.
CONTINUOUS_GESTURES = {"Thumb_Up", "Thumb_Down", "Open_Palm"}

def dispatch(label: str):
    action = GESTURE_ACTIONS.get(label)
    if action:
        print(f"[FIRE] {label}")
        action()
