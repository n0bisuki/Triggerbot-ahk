import subprocess
import tempfile
import os
import signal
import psutil
import sys
import json
import wmi 
import os
import zipfile
import requests
from ahk_code import * 
from termcolor import colored 
from datetime import datetime, timedelta
import time 
import shutil 
import colorama 
colorama.init()
# pip install psutil wmi




APP_VERSION = "1"

def SERVER_REQUEST():
    return {}

temp_zip_path = "resources.zip"
# target_dir = r"C:\Program Files\Strickerggtm\Triggerbot"
target_dir = r"H:\cheat\Triggerbot"
code_launcher = target_dir+r"/resources/v1/TriggerbotU64.exe"
temp_file_name = "fixed_script.ahk"
temp_file_path = os.path.join(tempfile.gettempdir(), temp_file_name)


def download_file(url, destination_path):
    """Download the file from the given URL to the destination path."""
    try:
        # Make a GET request to download the file
        response = requests.get(url)
        response.raise_for_status()  # Check if the request was successful

        # Write the content to the destination file
        with open(destination_path, 'wb') as file:
            file.write(response.content)
        # print(f"File downloaded successfully: {destination_path}") 
    except requests.exceptions.RequestException as e:
        # print(f"Error downloading the file: {e}")
        pass
def extract_zip(zip_path, extract_to_dir):
    """Extract the ZIP file to the specified directory."""
    try:
        # Check if the extraction directory exists, if not, create it
        if not os.path.exists(extract_to_dir):
            os.makedirs(extract_to_dir)
            # print(f"Created directory: {extract_to_dir}")
        
        # Extract the ZIP file
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to_dir)
            # print(f"Extracted to: {extract_to_dir}")
            pass
    except zipfile.BadZipFile:
        print(f"Error: The file is not a valid ZIP file or it is corrupted.")
    except Exception as e:
        # print(f"Error extracting the ZIP file: {e}")
        pass



def check_and_delete(exe_path):
    """Check if the directory and executable exist, and delete the executable if it does."""
    # Check if the directory exists
    dir_path = os.path.dirname(exe_path)
    if os.path.exists(dir_path):
        print(f"Directory exists: {dir_path}")
        
        # Check if the executable exists
        if os.path.isfile(exe_path):
            print(f"Executable found: {exe_path}")
            
            # Deleting the executable
            try:
                os.remove(exe_path)
                # print(f"Successfully deleted: {exe_path}")
            except Exception as e:
                # print(f"Error deleting file: {e}")
                pass
        else:
            # print(f"Executable does not exist: {exe_path}")
            pass
    else:
        # print(f"Directory does not exist: {dir_path}")
            pass

def CHECK_RESOURCE():
    """Check if the directory and executable exist, and delete the executable if it does."""
    # Check if the directory exists
    dir_path = os.path.dirname(code_launcher)
    return os.path.exists(dir_path)




    
def signal_handler():
    """Handle signals to clean up temporary files and stop scripts."""
    print("Script is being interrupted.")
    if os.path.exists(temp_file_path):
        os.remove(temp_file_path)
    sys.exit(0) 
# Register signal handler for termination signals
signal.signal(signal.SIGTERM, signal_handler)
signal.signal(signal.SIGINT, signal_handler)


def run_script(ahk_code_with_settings):
    """Run the AHK script and handle execution."""
    stop_script()
    # Write the AHK code to the temporary file
    with open(temp_file_path, 'w') as temp_file:
        temp_file.write(ahk_code_with_settings)
    try:
        result = subprocess.run([code_launcher, temp_file_path], check=True, capture_output=True, text=True)
        print("Script output:", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Error occurred:", e.stderr)
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
def stop_script():
    """Stop the currently running script."""
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        if proc.info['name'] == "TriggerbotU64.exe" and temp_file_name in " ".join(proc.info['cmdline']): 
            try:
                proc = psutil.Process(proc.info['pid'])
                proc.terminate()  # Gracefully terminate
                proc.wait(timeout=10)  # Wait for termination
            except psutil.NoSuchProcess:
                pass
     

# Path to JSON file
# Default settings to use if the JSON file does not exist
default_settings = {
    "licence": "xxxxxxxxxx",
    "PixelBox": 4,
    "PixelSens": 30,
    "PixelColor": "0xA145A3",
    "TapTime": 100,
    "HoldKey": "LAlt",
    "DelayTime": 0
}
json_file_path = os.getcwd()+'/settings.json'
def load_json_settings(file_path, default_settings):
    """Load JSON settings from a file, create one with defaults if it doesn't exist."""
    if not os.path.exists(file_path):
        # Create the file with default settings
        with open(file_path, 'w') as file:
            json.dump(default_settings, file, indent=4)
        print(f"File not found. Created a new settings file with default settings.")
    else:
        print(f"File found. Loading settings...")

    # Load the file and return its content
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data


def get_windows_device_id():
    try:
        # Create a WMI object
        wmi_obj = wmi.WMI()

        # Query the Win32_ComputerSystemProduct class to get the device ID
        for item in wmi_obj.Win32_ComputerSystemProduct():
            return item.UUID.strip()  # Strip any leading or trailing whitespaces
    except Exception as e:
        print("Error:", e)
        return None