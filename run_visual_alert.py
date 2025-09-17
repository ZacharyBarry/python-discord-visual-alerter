import pyautogui
import cv2
import numpy as np
import time
import smtplib
import requests

# ==============================================================================
# --- CONFIGURATION ---
# ==============================================================================

# --- Primary Alert Toggles ---
# Set these to True to enable an alert type, or False to disable it.
ENABLE_NTFY_ALERT = True
ENABLE_EMAIL_ALERT = True # This can be your backup alert.

# 1. Paste the four coordinate numbers you wrote down from the previous step.
#    Replace the example numbers with your numbers.
MONITOR_X1 = 2154  # <-- PASTE YOUR TOP-LEFT X HERE
MONITOR_Y1 = 873   # <-- PASTE YOUR TOP-LEFT Y HERE
MONITOR_X2 = 2239  # <-- PASTE YOUR BOTTOM-RIGHT X HERE
MONITOR_Y2 = 1201   # <-- PASTE YOUR BOTTOM-RIGHT Y HERE

# 2. Your Gmail credentials for sending the email alert.
SENDER_EMAIL = "SAMPLE@GMAIL.COM"  # <-- YOUR GMAIL ADDRESS
SENDER_APP_PASSWORD = "SAMPLE"  # <-- YOUR GMAIL APP PASSWORD
DESTINATION_EMAIL = "SAMPLE2@OUTLOOK.COM"  # <-- THE EMAIL THAT GETS THE ALERT

NTFY_TOPIC = "SAMPLE"

# 3. How often to check the screen (in seconds). 1 or 2 seconds is good.
CHECK_INTERVAL = 0.5

# 4. Cooldown period after sending an email (in seconds) to avoid spamming yourself.
COOLDOWN_PERIOD = 324 # 300 seconds = 5 minutes

# ==============================================================================
# --- END CONFIGURATION (DO NOT EDIT BELOW THIS LINE) ---
# ==============================================================================

# This is the specific yellow color for mentions in Discord's Light Theme (BGR format)
DISCORD_YELLOW_BGR = np.array([231, 239, 244])


def send_ntfy_notification():
    """Sends a high-priority push notification to the ntfy app."""
    if not ENABLE_NTFY_ALERT:
        return  # Do nothing if this alert type is disabled
    try:
        print("-> Attempting to send ntfy notification...")
        requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            headers={
                "Title": "DISCORD ROLE PINGED!",
                "Priority": "high",  # Use 'high' for a strong alert
                "Tags": "bell",
            },
            data="A yellow highlight was detected. Check your laptop now!"
        )
        print("--> SUCCESS: ntfy notification sent!")
    except Exception as e:
        print(f"--> ERROR: Failed to send ntfy notification: {e}")


def send_email_alert():
    """Sends an email alert via Gmail, then waits 15 seconds and sends a second one."""
    if not ENABLE_EMAIL_ALERT:
        return  # Do nothing if this alert type is disabled

    # --- First Email ---
    try:
        print("-> Attempting to send FIRST email alert...")
        subject = "ALERT: A watched role was likely mentioned on Discord!"
        body = ("A message with the yellow highlight color was detected in the monitored channel.\n\n"
                "Please check Discord immediately.")
        email_text = f"Subject: {subject}\n\n{body}"

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, DESTINATION_EMAIL, email_text.encode('utf-8'))
        server.quit()
        print("--> SUCCESS: FIRST email notification sent!")
    except Exception as e:
        print(f"--> ERROR: Failed to send FIRST email: {e}")

    # --- Wait for 15 seconds ---
    print("...Waiting 15 seconds before sending follow-up email...")
    time.sleep(15)

    # --- Second Email ---
    try:
        print("-> Attempting to send SECOND (follow-up) email alert...")
        # We can reuse all the variables from the first attempt
        subject_2 = "FOLLOW-UP ALERT: Watched Role Mentioned"
        body_2 = ("This is a follow-up alert. A role was pinged on Discord approximately 15 seconds ago.")
        email_text_2 = f"Subject: {subject_2}\n\n{body_2}"

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, DESTINATION_EMAIL, email_text_2.encode('utf-8'))
        server.quit()
        print("--> SUCCESS: SECOND email notification sent!")
    except Exception as e:
        print(f"--> ERROR: Failed to send SECOND email: {e}")


def check_screen_for_alert():
    """Takes a screenshot and checks for the specific yellow color."""
    region = (MONITOR_X1, MONITOR_Y1, MONITOR_X2 - MONITOR_X1, MONITOR_Y2 - MONITOR_Y1)
    try:
        screenshot = pyautogui.screenshot(region=region)
        screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        lower_bound = DISCORD_YELLOW_BGR - 3
        upper_bound = DISCORD_YELLOW_BGR + 3
        mask = cv2.inRange(screenshot, lower_bound, upper_bound)
        return np.any(mask)
    except Exception:
        return False


# --- Main Loop ---
print("--- Visual Monitor Started ---")
print(f"ntfy Alerts: {'ENABLED' if ENABLE_NTFY_ALERT else 'DISABLED'}")
print(f"Email Alerts: {'ENABLED' if ENABLE_EMAIL_ALERT else 'DISABLED'}")
print(f"Watching screen region: ({MONITOR_X1},{MONITOR_Y1}) to ({MONITOR_X2},{MONITOR_Y2})")
print(f"Checking every {CHECK_INTERVAL} second(s). Press Ctrl+C in the terminal to stop.")
print("-" * 30)

last_alert_time = 0
while True:
    try:
        if check_screen_for_alert():
            current_time = time.time()
            if (current_time - last_alert_time) > COOLDOWN_PERIOD:
                print(f"[{time.ctime()}] >>> MATCH FOUND! Yellow highlight detected. Triggering alerts...")
                send_ntfy_notification()
                send_email_alert()
                last_alert_time = current_time
                print(f"Cooldown started. No new alerts for {COOLDOWN_PERIOD / 60:.0f} minutes.")

        time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("\n--- Script stopped by user. ---")
        break
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Restarting check in 10 seconds...")
        time.sleep(10)