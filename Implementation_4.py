import cv2
import pyautogui
import numpy as np
import dxcam

# Define the precise color range for purple in the HSV color space
LOWER_COLOR = np.array([130, 50, 50])  # Lower bound for purple (HSV)
UPPER_COLOR = np.array([170, 255, 255])  # Upper bound for purple (HSV)

# Initialize the screen capture object for the full screen capture (region=None)
grabber = dxcam.create()

# Set the screen's field of view (FOV)
FOV = 1920  # Assuming 1920x1080 screen resolution (you can adjust this for your screen size)

def pixel_search(action="click"):
    # Capture the screen
    screen = grabber.grab()

    # Check if screen capture is valid
    if screen is None:
        print("Error: Screen capture failed.")
        return

    # Convert to HSV color space
    hsv = cv2.cvtColor(screen, cv2.COLOR_BGR2HSV)

    # Create a mask to detect only the purple color
    mask = cv2.inRange(hsv, LOWER_COLOR, UPPER_COLOR)

    # Optional: Dilate to remove small noise if needed (can be adjusted or removed for finer detection)
    dilated = cv2.dilate(mask, None, iterations=1)

    # Find contours in the dilated mask
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # If no contours are found, return
    if not contours:
        return

    # Get the largest contour (in case multiple purple regions are detected)
    contour = max(contours, key=cv2.contourArea)

    # Get the bounding box of the contour
    x, y, w, h = cv2.boundingRect(contour)

    # Set a small threshold for the size of the bounding box (adjust this value to detect very small regions)
    if w < 5 and h < 5:  # Adjust these values to your desired pixel box size (e.g., 5x5 px)
        # Calculate the center of the bounding box
        center = (x + w // 2, y + h // 2)

        # If action is "click" and the center is close to the FOV center, perform a click
        if action == "click" and abs(center[0] - FOV // 2) <= 4 and abs(center[1] - FOV // 2) <= 10:
            pyautogui.click()

# Main loop to repeatedly capture the screen and search for the purple color
def main_loop():
    while True:
        pixel_search(action="click")

if __name__ == "__main__":
    main_loop()
