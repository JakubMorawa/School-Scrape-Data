"""This module is used to find the mouse position to set"""

import time
import pyautogui

def findMouse():
    while True:
        print(pyautogui.position())
        time.sleep(1)

if __name__ == "__main__":
    findMouse()