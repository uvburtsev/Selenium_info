from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pyautogui
import pygetwindow as gw

## Можно задавать параметры браузера при запуске
chrome_options = Options()
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--disable-notifications")

## Для Дебага\Разработки можно не открывать новую сессию каждый раз, а подключаться уже к открытой сессии selenium
## Для этого нужно запустить сессию вручную командой в cmd: "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\selenium_profile"
## И доавить опцию ниже
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

## Запуск Chrome
driver: WebDriver = webdriver.Chrome(options=chrome_options)  # type: ignore
driver.maximize_window()

## Пример базового взаимодействия с элементами: поиск элемента - действие
el = driver.find_element(By.XPATH, "XPath")
# send_keys() - впечатывание. Есть другие методы, типа click()
el.send_keys("Text")
# Получение текста
str_text = el.text


## ActionChains позволяет собирать сложные действия и потом выполнять их как один сценарий
actions: ActionChains = ActionChains(driver)  # type: ignore

actions.move_to_element(el).click_and_hold().release().perform()
actions.move_to_element(el).perform()

## Пример метода ожидания элемента. Есть различные методы относительно того, что ожидаем: presence_of_element_located(locator), visibility_of_element_located(locator) и т.д.
dropdown_item = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "XPath"))
)
dropdown_item.click()


## Пример реализации не программных кликов через получение координат элемента и "физического" клика по координатам (библиотека pyautogui)
## Может не работать на VBox или RDP
# Фокусировака на окне браузера (библиотека pygetwindow)
window_chrome = gw.getWindowsWithTitle("Chrome")[0]
window_chrome.activate()

el = driver.find_element(By.XPATH, "XPath")

loc = el.location
size = el.size

center_x = loc["x"] + size["width"] / 2
center_y = loc["y"] + size["height"] / 2

pyautogui.click(center_x, center_y)
