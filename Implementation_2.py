import pyautogui
import time
from PIL import ImageGrab
import threading
import traceback

# Define settings
pixel_box = 10  # Size of the pixel box around the crosshair
pixel_sensitivity = 10  # Sensitivity for color matching
pixel_color = (161, 69, 163)  # Default color
tap_time = 0.05  # Time to hold the fire button
hold_key = 'shift'  # Key for Hold Mode
delay_time = 0.1  # Delay between checks
mode = "Off"  # Initial mode: Off, Constant, or Hold
restart_flag = False  # Flag to trigger restart


def get_pixel_color(x, y):
    """Get the color of the pixel at the specified coordinates."""
    screenshot = ImageGrab.grab(bbox=(x, y, x+1, y+1))
    return screenshot.getpixel((0, 0))


def is_color_match(target_color, current_color, sensitivity):
    """Check if two colors match within the given sensitivity."""
    return all(abs(int(tc) - int(cc)) <= sensitivity for tc, cc in zip(target_color, current_color))


def pixel_search():
    """Search for the target color in the defined pixel box and trigger a mouse click action."""
    screen_width, screen_height = pyautogui.size()
    left = screen_width // 2 - pixel_box
    top = screen_height // 2 - pixel_box
    right = screen_width // 2 + pixel_box
    bottom = screen_height // 2 + pixel_box

    screenshot = ImageGrab.grab(bbox=(left, top, right, bottom))
    pixels = screenshot.load()

    for x in range(screenshot.width):
        for y in range(screenshot.height):
            current_color = pixels[x, y]
            if is_color_match(pixel_color, current_color, pixel_sensitivity):
                time.sleep(tap_time)
                pyautogui.click()  # Simulate pressing the fire button
                return



def constant_mode():
    """Run the pixel search in constant mode."""
    global mode
    while mode == "Constant":
        pixel_search()
        time.sleep(delay_time)


def hold_mode():
    """Run the pixel search in hold mode, triggered by the hold key."""
    global mode
    while mode == "Hold":
        if pyautogui.keyDown(hold_key):
            pixel_search()
        time.sleep(delay_time)


def start_mode(new_mode):
    """Start the selected mode."""
    global mode
    global restart_flag
    mode = new_mode
    restart_flag = False  # Reset the restart flag
    if new_mode == "Constant":
        threading.Thread(target=constant_mode, daemon=True).start()
    elif new_mode == "Hold":
        threading.Thread(target=hold_mode, daemon=True).start()


def terminate():
    """Terminate the script."""
    global mode
    global restart_flag
    mode = "Off"
    restart_flag = True  # Set the restart flag to trigger a restart
    print("Script terminated. Restarting...")
    main()


def watchdog():
    """Monitor the script and restart if necessary."""
    global restart_flag
    while True:
        if restart_flag:
            print("Restarting script...")
            restart_flag = False
            main()
        time.sleep(1)


# Main control loop for switching modes
def main():
    print("Script started. Press '1' for Constant Mode, '2' for Hold Mode, '3' to Stop, or '4' to Exit.")

    try:
        while True:
            start_mode("Constant")
            # user_input = input("Enter mode (1=Constant, 2=Hold, 3=Stop, 4=Exit): ").strip()
            # if user_input == "1":
            #     print("Constant Mode activated.")
            #     start_mode("Constant")
            # elif user_input == "2":
            #     print("Hold Mode activated.")
            #     start_mode("Hold")
            # elif user_input == "3":
            #     print("Stopping all modes.")
            #     mode = "Off"
            # elif user_input == "4":
            #     terminate()
            #     break
            # else:
            #     print("Invalid input. Please try again.")
    except Exception as e:
        print("An error occurred:", e)
        print(traceback.format_exc())
        restart_flag = True


# Start the watchdog thread
threading.Thread(target=watchdog, daemon=True).start()

if __name__ == "__main__":
    main()
