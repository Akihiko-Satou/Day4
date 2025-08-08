import pyautogui
import time
import pyperclip
from pyautogui import ImageNotFoundException


url = "https://plotacademy.jp/"
image_path = "images/form.png"


pyautogui.hotkey("win")

time.sleep(3)

pyperclip.copy(url)

time.sleep(3)

pyautogui.hotkey("ctrl", "v")

time.sleep(3)

pyautogui.press("enter")

time.sleep(5)

try:
    location = pyautogui.locateOnScreen(image_path, confidence=0.7)
    img_center = pyautogui.center(location)
    pyautogui.click(img_center)
except pyautogui.ImageNotFoundException:
    print("画像が見つかりませんでした")


time.sleep(5)

try:
    location = pyautogui.locateOnScreen("images/form1.jpeg", confidence=0.5)
    img_center = pyautogui.center(location)
    pyautogui.click(img_center)
    pyautogui.write("AkihikoSatou")
except pyautogui.ImageNotFoundException:
    print("画像が見つかりませんでした")


time.sleep(2)

try:
    location = pyautogui.locateOnScreen("images/form2.jpeg", confidence=0.5)
    img_center = pyautogui.center(location)
    pyautogui.click(img_center)
    pyautogui.write("nagashima")
except pyautogui.ImageNotFoundException:
    print("画像が見つかりませんでした")

time.sleep(2)

try:
    location = pyautogui.locateOnScreen("images/form3.jpeg", confidence=0.7)
    img_center = pyautogui.center(location)
    pyautogui.click(img_center)
    pyautogui.write("a-satou@nagashima-s.co.jp")
except pyautogui.ImageNotFoundException:
    print("画像が見つかりませんでした")

time.sleep(2)

try:
    location = pyautogui.locateOnScreen("images/form4.jpeg", confidence=0.5)
    img_center = pyautogui.center(location)
    pyautogui.click(img_center)
    pyautogui.write("090-3645-4119")
except pyautogui.ImageNotFoundException:
    print("画像が見つかりませんでした")


time.sleep(2)

# pyautogui.scroll(-1000)
# time.sleep(2)

response = pyautogui.alert(text="処理が完了しました", title="通知", button="OK")
