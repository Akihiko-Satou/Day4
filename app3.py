from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
import pyautogui

driver = webdriver.Chrome()

driver.get("https://www.e-typing.ne.jp/roma/check/")
time.sleep(5)

driver.find_element(By.ID, "level_check_btn").click()
time.sleep(3)

driver.switch_to.frame("typing_content")

driver.find_element(By.ID, "start_btn").click()
time.sleep(3)

pyautogui.press("space")
time.sleep(5)

while True:
    try:
        type_text_element = driver.find_element(By.ID, "sentenceText")
        type_text = type_text_element.text
        pyautogui.write(type_text, interval=0.1)
        time.sleep(1)
    except NoSuchElementException:
        print("終了です")
        break

time.sleep(10)

driver.quit()
