import time
import os
import json
from datetime import datetime
from pynput import mouse, keyboard

# ================= SETTINGS =================
# F10: Exit the program
# ESC: Cancel the current recording session
# ============================================

recorded_data = []
is_recording = False
start_time = 0.0
last_pos = (0, 0)
last_saved_filename = None

def clear_console():
    """Clears the terminal screen for a cleaner UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def on_click(x, y, button, pressed):
    """Listens for Left-Click to start and stop data logging."""
    global is_recording, start_time, last_pos, recorded_data, last_saved_filename
    
    if button == mouse.Button.left:
        if pressed:
            # Start Recording
            is_recording = True
            start_time = time.perf_counter()
            last_pos = (x, y)
            recorded_data = []
            clear_console()
            print("\n[!] RECORDING: Logging active. Please perform the mouse movement.")
        else:
            # Stop Recording and Generate Curve
            if is_recording:
                is_recording = False
                print("\n[+] RECORDING FINISHED: Data successfully captured.")
                print("[-] Processing raw telemetry into time-based curve...")
                print("-" * 60)
                
                # Format: (Elapsed Time, Delta X, Delta Y)
                # Rounded to 2 decimal places to keep the array clean
                output = [(round(d[0], 2), d[1], d[2]) for d in recorded_data]
                
                print("Copy this array into your database or JSON config:")
                print(output)
                
                # --- AUTO SAVE TO JSON ---
                try:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"mouse_telemetry_{timestamp}.json"
                    
                    data_to_save = {
                        "generated_at": timestamp,
                        "data_points": len(output),
                        "curve_data": output
                    }
                    
                    with open(filename, "w", encoding="utf-8") as f:
                        json.dump(data_to_save, f, indent=4)
                        
                    last_saved_filename = filename
                    print(f"\n[💾] SUCCESS: Data automatically saved to -> {filename}")
                except Exception as e:
                    print(f"\n[❌] ERROR: Could not save JSON file. ({e})")
                
                print("-" * 60)
                print("\n[?] Press ESC to clear screen | Press BACKSPACE to delete this file | Press F10 to Exit.")

def on_move(x, y):
    """Tracks relative mouse movement while recording is active."""
    global is_recording, start_time, last_pos, recorded_data
    
    if is_recording:
        current_time = time.perf_counter() - start_time
        diff_x = x - last_pos[0]
        diff_y = y - last_pos[1]
        
        # Only log if the mouse actually moved (ignores idle holding)
        if diff_x != 0 or diff_y != 0:
            recorded_data.append((current_time, diff_x, diff_y))
            last_pos = (x, y)

def on_press(key):
    """Listens for hotkeys to manage the session."""
    global recorded_data, is_recording, last_saved_filename
    try:
        if key == keyboard.Key.esc:
            # Cancel current recording
            is_recording = False
            recorded_data = []
            clear_console()
            print("\n[!] SESSION CANCELED: Ready for the next recording attempt.")
            print("[?] Hold Left-Click to start recording again.")
            
        elif key == keyboard.Key.backspace:
            # Delete the last saved JSON file
            if last_saved_filename and os.path.exists(last_saved_filename):
                os.remove(last_saved_filename)
                print(f"\n[🗑️] TRASHED: Deleted bad recording -> {last_saved_filename}")
                last_saved_filename = None
            else:
                print("\n[!] No recent file to delete.")
                
        elif key == keyboard.Key.f10:
            # Terminate program
            print("\n[*] Shutting down Data Logger safely... Goodbye.")
            return False 
    except AttributeError:
        pass

def start_logger():
    """Initializes the UI and starts the background listeners."""
    clear_console()
    print("=" * 60)
    print(" 🛠️  HUMAN-INPUT DATA LOGGER 🛠️")
    print("=" * 60)
    print("A robust tool designed to capture physical mouse input and")
    print("translate it into a structured, time-based mathematical curve.")
    print("\n[ INSTRUCTIONS ]")
    print("1. Open any drawing tool or testing environment.")
    print("2. Hold Left-Click and move your mouse to simulate the desired path.")
    print("3. Release Left-Click to generate the curve data array.")
    print("\n[ CONTROLS ]")
    print("- ESC: Cancel recording / Clear screen")
    print("- BACKSPACE: Delete the last saved JSON file")
    print("- F10: Exit program")
    print("=" * 60)

    # Start listeners in the background
    mouse_listener = mouse.Listener(on_click=on_click, on_move=on_move)
    key_listener = keyboard.Listener(on_press=on_press)

    mouse_listener.start()
    key_listener.start()

    # Keep script running until F10 stops the key_listener
    key_listener.join()
    mouse_listener.stop()

if __name__ == "__main__":
    start_logger()