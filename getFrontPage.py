import pyautogui
import pyperclip
import webbrowser
import time


url = "https://www.usnews.com/education/best-high-schools/illinois/rankings"
adBlockerPosition = [2797,584]
htmlPosition = [2637,154]
copyPosition = [2771,360]
copyHTMLPosition = [3000, 360]
scrollDistance = -200000
scrollDuration = 0.5
loadMorePosition = [2628,484]

def main():
    webbrowser.open(url)
    closeADBlocker()
    loadWholePage()
    takeHTML()
    exportTxtFile()
    exitPage()

def exitPage():
    pyautogui.hotkey("ctrlleft", "w")

def loadWholePage():
    for i in range(9):
        for j in range(40):
            pyautogui.scroll(scrollDistance)
        time.sleep(scrollDuration)
        pyautogui.leftClick(loadMorePosition[0], loadMorePosition[1])
    for j in range(30):
            pyautogui.scroll(scrollDistance)
    
    

def closeADBlocker():
    time.sleep(3)
    pyautogui.leftClick(adBlockerPosition[0], adBlockerPosition[1])

def takeHTML():
    pyautogui.hotkey("ctrlleft", "shift", "c")
    time.sleep(2)
    pyautogui.rightClick(htmlPosition[0], htmlPosition[1])
    pyautogui.leftClick(copyPosition[0], copyPosition[1])
    pyautogui.leftClick(copyHTMLPosition[0], copyHTMLPosition[1])
    pyautogui.hotkey("ctrlleft", "shift", "i")
    
    
def exportTxtFile():
    text = pyperclip.paste()

    if not text.strip():
        print("Clipboard is empty — nothing to save.")
        exit()

    filename = f"frontPage.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)



if __name__ == "__main__":
    #main()
    pass