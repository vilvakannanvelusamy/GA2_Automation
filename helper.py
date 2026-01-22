import json
import os
import re
import string
import subprocess
import random
import time
from faulthandler import is_enabled
import tkinter as tk
from tkinter import messagebox
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.common.exceptions import ElementNotVisibleException, NoSuchElementException, InvalidElementStateException, \
    InvalidSessionIdException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
path = os.getcwd()

package_info = {
    "settings": {
        "package_name": "com.android.settings",
        "activity": "com.android.settings.Settings"
    },
    "cooktop": {
        "package_name": "com.android.settings",
        "activity": "com.android.settings.Settings$CooktopLightDashboardActivity"
    },
    "sub_settings": {
        "package_name": "com.android.settings",
        "activity": "com.android.settings.SubSettings"
    },
    "cover_screen": {
        "package_name": "com.android.settings",
        "activity": "com.android.settings.Settings$CoverScreenDashboardActivity"
    },
    "memo": {
        "package_name": "com.lge.hamemo",
        "activity": "com.lge.hamemo.ui.main.MainActivity"
    },
    "system_ui": {
        "package_name": "com.lge.launcher3",
        "activity": "com.lge.launcher3.LauncherExtension"
    },
    "home":{
        "package_name": " ",
        "activity": " "
    }

}


def get_root():
    return str(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def startApp(driver, module):
    # root_path = get_root()
    # package_info_path = root_path + "/configuration/package_info.json"
    # get_package_info = load_json(package_info_path)
    package_name = package_info[module.lower()]["package_name"]
    activity_name = package_info[module.lower()]["activity"]
    app_details = f"{package_name}/{activity_name}"
    driver.execute_script("mobile:startActivity",
                          {
                              "intent": app_details
                          }
                          )
    return "startapp"


def load_json(file_path):
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            json_data = json.load(f)
        return json_data
    except Exception as e:
        print("Error while loading Json file: {}".format(str(e)))


def byte_convertor(size_list):
    defs = {'B': 1, 'KB': 1024, 'MB': 1024 ** 2, 'GB': 1024 ** 3, 'TB': 1024 ** 4}
    total = 0
    for e in size_list:
        lh, rh = e.split()
        total = total + float(lh) * defs[rh]
    return int(total / defs["GB"])


def getLocationAndClick(locator, driver):
    element = get_element(driver, locator)
    x_cor = element.location.get('x')
    y_cor = element.location.get('y')
    driver.execute_script('mobile: clickGesture', {'x': int(x_cor), 'y': int(y_cor)})


def getSystemBrightnessLevel():
    with subprocess.Popen("adb shell settings get system screen_brightness",
                          shell=True,
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          ) as your_process:
        output, err = your_process.communicate()
    return output.decode("utf-8")


def scroll_down_p1(driver, height):
    driver.execute_script('mobile: scrollGesture', {
        'left': 100, 'top': 100, 'width': 200, 'height': height,
        'direction': 'down',
        'percent': 3.0
    })

def scroll_down_p2(driver, height):
    driver.execute_script('mobile: scrollGesture', {
        'left': 1193, 'top': 107, 'width': 200, 'height': height,
        'direction': 'down',
        'percent': 3.0
    })


def pressAction(driver, button):
    if button == "BACK":
        driver.press_keycode(AndroidKey.BACK)


def get_elements(driver, locator):
    return driver.find_elements(locator[0], locator[1])


def get_element(driver, locator):
    return driver.find_element(locator[0], locator[1])




def get_text_list(driver, locator):
    text = list()
    element_list = driver.find_elements(locator[0], locator[1])
    for element in element_list:
        text.append(element.text.strip())
    return text


def verify_text(driver, text):
    return driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")').is_displayed()


def get_element_by_text(driver, text):
    return driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")')


def get_dark_theme(driver):
    return driver.execute_script("mobile:shell", {"command": "cmd uimode night"}).split(":")[1].strip()


def get_page_header(driver, textinput):
    return driver.find_element(AppiumBy.XPATH,
                               f'//android.view.ViewGroup[@resource-id="com.android.settings:id/content_parent'
                               f'"]//android.view.ViewGroup['
                               f'@resource-id="com.android.settings:id/action_bar"]/android.widget.TextView[@text="'
                               f'{textinput}"]')


def get_toggle_button(driver, textInput):
    return driver.find_element(AppiumBy.XPATH,
                               f'//android.widget.TextView[@text="{textInput}"]/ancestor::*[@class="android.widget.LinearLayout"][1]//*[@resource-id="android:id/switch_widget"]')


def extract_hour(time_str):
    # Regex pattern to match only the hour part (before ':')
    hour_pattern = r'(\d{1,2})(?::\d{2} [APM]{2})'
    match = re.search(hour_pattern, time_str)
    if match:
        return int(match.group(1))  # Convert the matched hour to an integer
    # return None


def getModelNumber():
    with subprocess.Popen("adb shell getprop ro.product.model",
                          shell=True,
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          ) as your_process:
        output, err = your_process.communicate()
    return output.decode("utf-8")


def getAndroidVersion():
    with subprocess.Popen("adb shell getprop ro.build.version.release",
                          shell=True,
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          ) as your_process:
        output, err = your_process.communicate()
    return output.decode("utf-8")


def generate_random_string(length):
    result = ''.join(random.choices(string.ascii_uppercase +
                                    string.digits, k=length))
    return result


def contains_text(driver, note):
    return driver.find_element(AppiumBy.XPATH, f'//android.widget.RelativeLayout[@content-desc=", {note} "]')


def terminate_app(driver, module):
    driver.terminate_app(package_info[module.lower()]["package_name"])

def scroll_till_visible(driver, element):
    flag = 0
    while flag == 0:
        try:
            flag = 1
            get_element(driver, element).click()
        except (NoSuchElementException, ElementNotVisibleException):
            flag = 0
            scroll_down_p1(driver, 200)


def drag_and_drop_folder(driver, index1, index2):
    position1 = driver.find_element(AppiumBy.XPATH,
                                    f'(//android.widget.ImageView[@resource-id="com.lge.hamemo:id/dragger"])[{index1}]')
    position2 = driver.find_element(AppiumBy.XPATH,
                                    f'(//android.widget.ImageView[@resource-id="com.lge.hamemo:id/dragger"])[{index2}]')
    position1_text = driver.find_element(AppiumBy.XPATH,
                                         f'(//android.widget.TextView[@resource-id="com.lge.hamemo:id/category"])[{index1}]').text
    driver.drag_and_drop(position1, position2)
    time.sleep(2)
    position2_text = driver.find_element(AppiumBy.XPATH,
                                         f'(//android.widget.TextView[@resource-id="com.lge.hamemo:id/category"])[{index2}]').text

    return position1_text, position2_text

def swipe(driver,a,b,c,d,timestamp):
    driver.swipe(a,b,c,d,timestamp)

def swipe_until_element_found(driver, element, startX,startY,endX,endY,duration,timeout=60):
    start_time = time.time()
    while True:
        try:
            swipe(driver,startX,startY,endX,endY,duration)
            if get_element(driver, element).is_displayed():
                return True
        except Exception as e:
            if time.time() - start_time > timeout:
                print(f"Timeout reached while waiting for {element}")
                return False
        time.sleep(1)

def press_back_button(driver):
    driver.press_keycode(AndroidKey.BACK)

def home_button(driver):
    try:
        if not driver.session_id:
            print("[ERROR] Driver session not started")
            return
        driver.press_keycode(AndroidKey.HOME)
    except InvalidSessionIdException:
        print("[ERROR] Cannot press HOME, driver session is dead")

def wait_until_isenable(driver,element,timeout):
    wait = WebDriverWait(driver, timeout)
    wait.until(lambda driver: get_element(driver, element).is_enabled())

def tap_coordinate(driver,x,y):
    driver.tap([(x,y)])

def verify_toast_message(driver,expected_toast):
    toast_element = WebDriverWait(driver, 5, 0.1).until(
        expected_conditions.presence_of_element_located((AppiumBy.XPATH, f"//*[contains(@text, '{expected_toast}')]"))
    )
    return toast_element


def verify_action(prompt_title: str, prompt_message: str, failure_message: str):
    # Create a hidden root window
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    root.attributes("-topmost", True)  # Bring on top of all windows

    print(f"[INFO] A popup has appeared: {prompt_title} - waiting for user confirmation...")
    response = messagebox.askquestion(title=prompt_title, message=prompt_message, parent=root)

    root.destroy()  # Destroy the hidden root window

    if response.lower() != 'yes':
        print(f"[WARN] User did not confirm: {failure_message}")
        raise ElementNotVisibleException(failure_message)
    else:
        print("[INFO] User confirmed the action.")


def long_press(driver, x, y, duration_ms=2000):
    try:
        driver.execute_script("mobile: longClickGesture", {
            "x": x,
            "y": y,
            "duration": duration_ms
        })
        print(f"[INFO] Successfully long-pressed at ({x}, {y}) for {duration_ms} ms")
    except Exception as e:
        print(f"[ERROR] Long press failed: {e}")



def drag_by_coordinates(driver,a,b,c,d,time_duration=500):
    swipe(driver,a,b,c,d,time_duration)
