import pyautogui
import random
import time
import webbrowser
import pyperclip 


TypoPool = "qwertyuiopasdfghjklzxcvbnm"

def calculate_delay(wpm: int) -> float:
    
    return 60.0 / (int(wpm) * 5)

def jitter(base_delay: float) -> float:
    return base_delay * random.uniform(0.6, 1.4)

def random_typo(correct_char: str) -> str:
    candidates = [c for c in TypoPool if c != correct_char.lower()]
    return random.choice(candidates)

def type_char(char: str):
    if char == "\n":
        pyautogui.press("enter")
    elif char == "\t":
        pyautogui.press("tab")
    else:
        pyautogui.typewrite(char, interval=0)

def open_google_doc(doc_link):
    print(f"Opening: {doc_link}")
    webbrowser.open(doc_link)
    print("Loading Google Doc... please wait 10 seconds.")
    time.sleep(10)

    pyautogui.click(x=500, y=500)
    print("Document focused! Starting to type...")

def type_text(text, base_delay, error_rate):
    total_chars = len(text)
    for i, char in enumerate(text):
        
        if i % 10 == 0:
            print(f"Progress: {i}/{total_chars} characters typed...", end="\r")

        if char not in (" ", "\n", "\t") and random.random() < error_rate:
            type_char(random_typo(char))
            time.sleep(jitter(base_delay))
            time.sleep(random.uniform(0.2, 0.5)) 
            pyautogui.press("backspace")
            time.sleep(jitter(base_delay * 0.5))
            type_char(char)
        else:
            type_char(char)
            
        time.sleep(jitter(base_delay))

def main():
    pyautogui.FAILSAFE = True
    
    print("--- Auto-Typer Settings ---")
    wpm_input = input("WPM target (e.g., 60): ")
    typo_input = input("Mistakes per 100 chars (e.g., 2): ")
    target_doc = input("Google Doc Link: ")
    
    print("\n[ACTION REQUIRED] Copy the text you want to type to your clipboard.")
    input("Once copied, press ENTER here to begin...")
    
   
    text_to_print = pyperclip.paste()
    
    if not text_to_print.strip():
        print("Error: Clipboard is empty!")
        return

    try:
        base_delay = calculate_delay(wpm_input)
        error_rate = float(typo_input) / 100.0
    except ValueError:
        print("Error: Invalid numbers for WPM or Typo rate!")
        return

    open_google_doc(target_doc)
    type_text(text_to_print, base_delay, error_rate)
    print("\n\nDone! All text has been typed.")

if __name__ == "__main__":
    main()
