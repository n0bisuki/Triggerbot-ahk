import pyautogui
import threading
import time
from tkinter import Tk, Label, Button, Frame, IntVar, StringVar, Checkbutton

# Default configuration
config = {
    "PixelBox": 50,
    "PixelSens": 10,
    "PixelColor": "0xFEFE40",
    "TapTime": 100,
    "HoldKey": "Shift",
    "DelayTime": 50,
    "toggle_bunny_hop": False,
    "trigger_bot_status": "Off",
}

# Bunny Hop Logic
def bunny_hop():
    while config["toggle_bunny_hop"]:
        pyautogui.keyDown("space")
        time.sleep(0.05)
        pyautogui.keyUp("space")
        time.sleep(0.05)

# Trigger Bot Logic
def pixel_search():
    box_size = config["PixelBox"]
    sens = config["PixelSens"]
    color = config["PixelColor"]
    tap_time = config["TapTime"]
    delay_time = config["DelayTime"]
    screen_width, screen_height = pyautogui.size()
    left_bound = screen_width // 2 - box_size
    right_bound = screen_width // 2 + box_size
    top_bound = screen_height // 2 - box_size
    bottom_bound = screen_height // 2 + box_size

    # Replace this with an actual implementation of pixel detection
    # e.g., using OpenCV or PyAutoGUI's pixel matching.
    def is_color_detected():
        # Dummy function for detection logic
        return False  # Replace with real pixel search logic

    while config["trigger_bot_status"] != "Off":
        if is_color_detected():
            if not pyautogui.mouseDown():
                time.sleep(delay_time / 1000.0)
                pyautogui.click()
                time.sleep(tap_time / 1000.0)

# GUI
def toggle_bunny_hop():
    config["toggle_bunny_hop"] = not config["toggle_bunny_hop"]
    if config["toggle_bunny_hop"]:
        threading.Thread(target=bunny_hop, daemon=True).start()

def update_trigger_bot_status(new_status):
    config["trigger_bot_status"] = new_status
    if new_status in ["Constant", "Hold Mode"]:
        threading.Thread(target=pixel_search, daemon=True).start()

def build_gui():
    root = Tk()
    root.title("Trigger Bot")
    root.geometry("500x400")
    root.configure(bg="black")

    frame = Frame(root, bg="black")
    frame.pack(pady=20)

    # Display Configurations
    Label(frame, text="PixelBox: ", bg="black", fg="white").grid(row=0, column=0)
    Label(frame, textvariable=StringVar(value=config["PixelBox"]), bg="black", fg="white").grid(row=0, column=1)

    Label(frame, text="PixelSens: ", bg="black", fg="white").grid(row=1, column=0)
    Label(frame, textvariable=StringVar(value=config["PixelSens"]), bg="black", fg="white").grid(row=1, column=1)

    Label(frame, text="PixelColor: ", bg="black", fg="white").grid(row=2, column=0)
    Label(frame, textvariable=StringVar(value=config["PixelColor"]), bg="black", fg="white").grid(row=2, column=1)

    Label(frame, text="TapTime: ", bg="black", fg="white").grid(row=3, column=0)
    Label(frame, textvariable=StringVar(value=config["TapTime"]), bg="black", fg="white").grid(row=3, column=1)

    Label(frame, text="HoldKey: ", bg="black", fg="white").grid(row=4, column=0)
    Label(frame, textvariable=StringVar(value=config["HoldKey"]), bg="black", fg="white").grid(row=4, column=1)

    Label(frame, text="DelayTime: ", bg="black", fg="white").grid(row=5, column=0)
    Label(frame, textvariable=StringVar(value=config["DelayTime"]), bg="black", fg="white").grid(row=5, column=1)

    # Buttons for Modes
    Button(frame, text="Constant Mode", command=lambda: update_trigger_bot_status("Constant")).grid(row=6, column=0, pady=10)
    Button(frame, text="Hold Mode", command=lambda: update_trigger_bot_status("Hold Mode")).grid(row=6, column=1, pady=10)
    Button(frame, text="Turn Off", command=lambda: update_trigger_bot_status("Off")).grid(row=6, column=2, pady=10)
    Button(frame, text="Exit", command=root.destroy).grid(row=7, column=1, pady=10)

    # Toggle Bunny Hop
    bunny_hop_var = IntVar()
    Checkbutton(root, text="Enable Bunny Hop", variable=bunny_hop_var, command=toggle_bunny_hop, bg="black", fg="white").pack(pady=10)

    root.mainloop()

# Run the GUI
build_gui()
