# DocTyper

DocTyper is a simple Python automation script that types clipboard text into a Google Doc using the mouse and keyboard automation library `pyautogui`.

## Features

- Types text from the clipboard into an open Google Document
- Simulates human typing speed based on a WPM target
- Introduces optional typing errors and corrections for realism
- Supports `Enter` and `Tab` keys in the pasted text

## Requirements

- Python 3.8+
- `pyautogui`
- `pyperclip`

## Installation

1. Install Python if it is not already installed.
2. Install dependencies:

```powershell
pip install pyautogui pyperclip
```

## Usage

1. Open the Google Doc you want DocTyper to type into.
2. Copy the text you want typed to your clipboard.
3. Run the script:

```powershell
python DocTyper.py
```

4. Enter the requested values:
   - WPM target (e.g., `60`)
   - Mistakes per 100 chars (e.g., `2`)
   - Google Doc link
5. After the prompt, press `ENTER` to begin.

## Notes

- DocTyper will open the provided Google Doc link in your default browser and wait for 10 seconds before clicking on the page to focus the document.
- Keep your mouse within the screen bounds; `pyautogui.FAILSAFE` is enabled, so moving the mouse to a corner will stop the script.
- The script types directly into the document, so do not use the keyboard or mouse while it is running.


