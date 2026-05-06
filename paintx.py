import subprocess
import time
import pyautogui
subprocess.Popen(["mspaint.exe"])
time.sleep(2) # Wait for it to open

pyautogui.moveTo(1000,500)
pyautogui.dragTo(1000+500, 1000, duration=3)  # drag mouse to XY
