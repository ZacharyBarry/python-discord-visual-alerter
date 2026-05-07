# Discord Visual Ping Monitor

A lightweight, computer-vision-based Python script that monitors a specific region of your screen for Discord "mention" highlights. Because it uses screen capture instead of the Discord API, it requires zero bot tokens and completely bypasses Discord's API rate limits and developer TOS. 

When a yellow mention highlight (Discord Light Theme) is detected, the script triggers immediate push notifications via `ntfy.sh` and fallback email alerts.

## ✨ Features
* **Zero API Integration:** Uses OpenCV and PyAutoGUI to visually scan the screen.
* **Dual Notification System:** Instant push notifications via ntfy and secondary email alerts via SMTP.
* **Anti-Spam Cooldown:** Built-in cooldown timers prevent notification spam if a channel is repeatedly pinged.
* **Coordinate Mapping Tool:** Includes a companion script to easily map the exact screen coordinates you want to monitor.

## 🛠️ Prerequisites
You will need Python 3 installed, along with a few dependencies.

```bash
pip install pyautogui opencv-python numpy requests
