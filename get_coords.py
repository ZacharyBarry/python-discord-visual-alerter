import pyautogui
import time

print("This script will help you find the coordinates for the monitoring area.")
print("Make sure your Discord window is maximized and showing the target channel.")
print("-" * 30)

print("\nMove your mouse to the TOP-LEFT corner of the message list.")
print("This should be just above the first message, inside the channel window.")
print("You have 5 seconds...")
time.sleep(5)
topLeft = pyautogui.position()
print(f"Top-Left corner recorded: {topLeft}")

print("\nMove your mouse to the BOTTOM-RIGHT corner of the message list.")
print("This should be just below the last visible message.")
print("You have 5 seconds...")
time.sleep(5)
bottomRight = pyautogui.position()
print(f"Bottom-Right corner recorded: {bottomRight}")

print("\n--- WRITE THESE 4 NUMBERS DOWN! ---")
print(f"MONITOR_X1 = {topLeft.x}")
print(f"MONITOR_Y1 = {topLeft.y}")
print(f"MONITOR_X2 = {bottomRight.x}")
print(f"MONITOR_Y2 = {bottomRight.y}")
print("-" * 30)
input("Press Enter to exit.")