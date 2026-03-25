# pyinstaller --onefile --uac-admin --icon=H:\cheat\assets\ico\hotkey.ico triggerbot.py

from header import *
global RESPONSE

def DOWNLOAD_FILE():
    print(colored("[Alert]", "green"), colored("File downloading...", "white"))
    # Download the file
    download_file(RESPONSE["triggerbot"]["download"], temp_zip_path)
    # Extract the downloaded ZIP file
    extract_zip(temp_zip_path, target_dir)
    # Clean up the temporary ZIP file
    if os.path.exists(temp_zip_path):
        os.remove(temp_zip_path)
        print(f"Temporary ZIP file deleted: {temp_zip_path}")



def startCheat(APP_VERSION,settings):
    if APP_VERSION in str(RESPONSE["triggerbot"]["v"]):
        print(
            colored("[Alert]", "green"),
            colored(
                "Nice you are using updated version",
                "white",
            ),
        )
        if not CHECK_RESOURCE():
            DOWNLOAD_FILE()
        else:
            pixel_box = settings.get("PixelBox", 50)  # Default value if key is not present
            pixel_sens = settings.get("PixelSens", 10)
            pixel_color = settings.get("PixelColor", "0xFFFFFF")
            tap_time = settings.get("TapTime", 100)
            hold_key = settings.get("HoldKey", "Space")
            delay_time = settings.get("DelayTime", 200)
            ahk_code_with_settings = ahk_code(pixel_box, pixel_sens, pixel_color, tap_time, hold_key, delay_time)
            run_script(ahk_code_with_settings)
    else:
        print(
            colored("[Alert]", "red"),
            colored(
                "Please visit our server and contact the admin and collect the latest update software.",
                "white",
            ),
        )


def update_wid_by_key(key, new_wid):
    bucket_name = "license"
    try:
        url = f"{FIREBASE_REALTIME_DATABASE}/{bucket_name}/{key}" + FIREBASE_DATABASE_SECRETE
        update_data = {
            "wid": new_wid
        }
        requests.patch(url, json=update_data) 
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: SERVER")



if __name__ == "__main__":
    settings = load_json_settings(json_file_path, default_settings)
    RESPONSE = SERVER_REQUEST()
    license_key = get_windows_device_id() 
    try:
        license_data = RESPONSE.get("license", {}).get(settings["licence"], {})
        
        # Validate license type
        if license_data and "triggerbot" in license_data["type"]:
            
            # Check if `wid` is empty (unclaimed license)
            if license_data.get("wid", "") == "":
                update_wid_by_key(settings["licence"], license_key)
                print(
                    colored("[Alert]", "green"),
                    colored("The license key is claimed on your device ID.", "white"),
                )
                startCheat(APP_VERSION, settings)

            # If the license is already claimed, validate the device and license expiry
            elif license_key == license_data["wid"]:
                creation_date = license_data["create"]
                days_allowed = int(license_data["day"])
                
                # Parse the creation date
                day, month, year = map(int, creation_date.split("-"))
                specific_time = datetime(year, month, day)
                now = datetime.now()
                
                # Calculate the days difference
                difference = now - specific_time
                days_used = difference.days
                
                if days_allowed > days_used:
                    print(f"Day left: {days_allowed - days_used}")
                    startCheat(APP_VERSION, settings)
                else:
                    print(f"Day left: 0")
                    print(
                        colored("[Alert]", "red"),
                        colored("The license you provided is not valid!", "white"),
                    )
                    sys.exit()

            else:  # `wid` mismatch
                if os.path.exists(target_dir):
                    shutil.rmtree(target_dir, ignore_errors=True)  
                print(
                    colored("[Alert]", "red"),
                    colored("The license you provided is not valid!", "white"),
                )
                sys.exit()

        else:  # Invalid license or missing data
            if os.path.exists(target_dir):
                shutil.rmtree(target_dir, ignore_errors=True)  
            print(
                colored("[Alert]", "red"),
                colored("The license you provided is not valid!", "white"),
            )
            sys.exit()

    except KeyError as e:
        print(f"KeyError: Missing key {e}")
    except Exception as e:
        print(f"An error occurred: {e}")