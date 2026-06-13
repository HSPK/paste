import string
import time

import pyautogui
import pyperclip


DELAY = 3
INTERVAL = 0.01


def type_text(text: str) -> None:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    for index, line in enumerate(lines):
        pyautogui.write(line, interval=INTERVAL)

        if index < len(lines) - 1:
            pyautogui.hotkey("shift", "enter")


def main() -> None:
    text = pyperclip.paste()
    if not text:
        raise ValueError("Clipboard is empty.")

    allowed_chars = set(string.printable)
    invalid_chars = sorted({char for char in text if char not in allowed_chars})
    if invalid_chars:
        raise ValueError("Clipboard text must be English/ASCII for pyautogui.write().")

    line_count = text.replace("\r\n", "\n").replace("\r", "\n").count("\n") + 1
    print(f"Clipboard loaded: {len(text)} characters, {line_count} lines.")
    print(f"Click the target input field within {DELAY} seconds.")
    time.sleep(DELAY)
    print("Typing now...")
    type_text(text)


if __name__ == "__main__":
    main()
