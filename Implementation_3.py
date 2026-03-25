import cv2
import numpy as np
import pyautogui
import keyboard
import time

# Define default values (You can set these dynamically or as per your needs)
PixelBox = 50
PixelSens = 10
PixelColor = (255, 255, 255)  # white color (BGR format for OpenCV)
TapTime = 0.1
HoldKey = 'space'  # Example: spacebar
DelayTime = 0.1

# Set up region of interest (ROI)
screen_width, screen_height = pyautogui.size()
leftbound = screen_width / 2 - PixelBox
rightbound = screen_width / 2 + PixelBox
topbound = screen_height / 2 - PixelBox
bottombound = screen_height / 2 + PixelBox

def get_screen():
    # Capture the screen using PyAutoGUI, then convert to NumPy array for OpenCV
    leftbound_int = int(leftbound)
    rightbound_int = int(rightbound)
    topbound_int = int(topbound)
    bottombound_int = int(bottombound)
    
    screenshot = pyautogui.screenshot(region=(leftbound_int, topbound_int, rightbound_int-leftbound_int, bottombound_int-topbound_int))
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    return frame


def pixel_search():
    frame = get_screen()
    # Search for the specific color pixel within the captured screen
    lower_color = np.array([PixelColor[0] - PixelSens, PixelColor[1] - PixelSens, PixelColor[2] - PixelSens])
    upper_color = np.array([PixelColor[0] + PixelSens, PixelColor[1] + PixelSens, PixelColor[2] + PixelSens])

    mask = cv2.inRange(frame, lower_color, upper_color)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        # If a matching color is found, perform actions
        for contour in contours:
            if cv2.contourArea(contour) > 50:  # Ignore small contours
                x, y, w, h = cv2.boundingRect(contour)
                pyautogui.click(x + leftbound, y + topbound)  # Simulate a mouse click on the pixel position
                time.sleep(TapTime)

def main_loop():
    while True:
        if keyboard.is_pressed(HoldKey):  # If the hold key is pressed, perform actions
            pixel_search()
        time.sleep(DelayTime)

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("Program terminated.")
