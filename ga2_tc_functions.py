# ga2_tc_functions.py
import logging
import time

import selenium
from appium import webdriver
from appium.options.common import AppiumOptions
from prettytable import PrettyTable
from selenium.common.exceptions import InvalidSessionIdException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC, expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from appium.webdriver.extensions.android.nativekey import AndroidKey
import tkinter.messagebox
from tkinter import messagebox
from tkinter.messagebox import askokcancel, showinfo, WARNING

from helper import *
from utils.coordinates import WEATHER_WIDGET, VOLUME_BUTTON, VOLUME_SLIDER_LEFT, VOLUME_SLIDER_RIGHT, \
    VOLUME_SLIDER_PLUS, VOLUME_SLIDER_MINUS, VOLUME_SLIDER_LEVEL1, BRIGHTNESS_BUTTON, BRIGHTNESS_SLIDER_RIGHT, \
    BRIGHTNESS_SLIDER_LEFT

p_table = PrettyTable(['#', 'TC ID', 'TC TITLE', 'RESULT', 'ITERATION', 'DURATION', 'REMARKS'])
p_table._max_width = {'#': 10, 'TC ID': 12, 'TC TITLE': 250, 'RESULT': 20, 'ITERATION': 10, 'DURATION': 10,
                      'REMARKS': 60}

test_result, remarks, driver, wait = 0, 0, 0, 0
logging.basicConfig(level=logging.INFO)


def driver_init(device_id):
    global remarks, test_result, driver, wait
    cap = {
        "platformName": "Android",
        "appium:automationName": "uiautomator2",
        "appium:platformVersion": "12",
        "appium:deviceName": str(device_id),  #MKEU1839T895DRGCI4X
        "appium:noReset": True,
        "newCommandTimeout":300
    }
    url = "http://localhost:4723"
    driver = webdriver.Remote(url, options=AppiumOptions().load_capabilities(cap))
    driver.implicitly_wait(5)
    wait = WebDriverWait(driver, 25)
    driver.press_keycode(AndroidKey.HOME)
    # init
    test_result = "Fail"
    remarks = "Failing"




# driver.press_keycode(AndroidKey.BACK)


def tc1_aiqem_14123(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    print("Entering AIQEM-14123")
    tc_id = "AIQEM-14123"
    tc_title = "TC - Settings - Network & internet - 0001"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)
    try:
        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 200)
        get_element(driver, network_and_internet).click()
        remarks = "Network & internet Page has not opened"
        assert get_element(driver, network_and_internet_head).is_displayed()
        remarks = 'Internet or private dns options is not displayed'
        assert get_element(driver, internet).is_displayed() is True
        assert get_element(driver, private_dns).is_displayed() is True
        test_result = "Pass"
        remarks = "Working Fine"
    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError):
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")
    finally:
        home_button()
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print("Leaving AIQEM-14123")

#
def tc1_aiqem_15246(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-15246"
    print(f"Entering {tc_id}")
    tc_title = "TC - Settings - Verify new AP is added"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)
    try :
        # Wrong Password
        execute_network_settings_test('Test')
        get_element(driver, security_tap_password).send_keys('LG12@soft34')
        get_element(driver, button_1).click()
        expected_toast = 'Failed to save network'
        toast_element = verify_toast_message(driver, expected_toast)
        if toast_element :
            print(f"Toast appeared: {toast_element.text}")
            remarks = f"Toast displayed: {expected_toast}"

        # Right Password
        execute_network_settings_test('iPhone')
        get_element(driver, security_tap_password).send_keys('1234567890')
        get_element(driver, button_1).click()

        test_result = "Pass"
        remarks = "Working Fine"
    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")
    finally :
        home_button(driver)
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def execute_network_settings_test(network_name):
    global remarks, test_result, driver

    startApp(driver, 'cooktop')
    scroll_down_p1(driver, 200)

    get_element(driver, network_and_internet).click()
    remarks = "Network & internet Page has not opened"
    assert get_element(driver, network_and_internet_head).is_displayed()

    remarks = 'Internet or private dns options is not displayed'
    assert get_element(driver, internet).is_displayed()
    assert get_element(driver, private_dns).is_displayed()

    get_element(driver, internet).click()

    if swipe_until_element_found(driver, add_network, 1348, 939, 1344, 336, 1000):
        get_element(driver, add_network).click()
        remarks = "Add network button is not displayed"
        assert get_element(driver, add_network).is_displayed()

    get_element(driver, ssid).send_keys(network_name)
    press_back_button(driver)

    remarks = "Save button is not activated"
    time.sleep(1)
    assert get_element(driver, button_1).get_attribute('enabled') == 'true'

    get_element(driver, security_tap).click()

    assert all([
        get_element(driver, security_tap_pop_up).is_displayed(),
        get_element(driver, security_tap_NONE).is_displayed(),
        get_element(driver, security_tap_Enhanced_Open).is_displayed(),
        get_element(driver, security_tap_WEP).is_displayed(),
        get_element(driver, security_tap_WPA_WPA2_Personal).is_displayed(),
        get_element(driver, security_tap_WPA3_Personal).is_displayed()
    ])

    get_element(driver, security_tap_NONE).click()

    try:
        if any([
            get_element(driver, security_tap_NONE).is_displayed(),
            get_element(driver, security_tap_Enhanced_Open).is_displayed(),
            get_element(driver, security_tap_WEP).is_displayed(),
            get_element(driver, security_tap_WPA_WPA2_Personal).is_displayed(),
            get_element(driver, security_tap_WPA3_Personal).is_displayed()
        ]):
            remarks = "Pop up doesn't close"
            raise ElementNotVisibleException
    except:
        pass  # Expected pop-up to close

    get_element(driver, security_tap).click()
    get_element(driver, security_tap_WEP).click()

    remarks = 'Password field is not displaying'
    assert get_element(driver, security_tap_password).is_displayed() is True


def tc1_aiqem_23392(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-23392"
    print(f"Entering {tc_id}")
    tc_title = "TC - Settings - TC - Settings- Manual"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)
    try:
        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 600)
        scroll_down_p1(driver, 600)
        scroll_down_p1(driver, 600)
        get_element(driver,owner_manual).click()
        wait_until_isenable(driver,web_page_header,10000)
        remarks = 'Unable to find the Web page'
        assert get_element(driver,web_page_header).is_displayed() is True

        test_result = "Pass"
        remarks = "Working Fine"
    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError):
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")
    finally:
        home_button(driver)
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def wait_for_display_and_click(driver, element, timeout=30, error_msg="Element not found or not clickable"):
    start_time = time.time()
    while time.time() - start_time <= timeout:
        try:
            if get_element(driver, element).is_displayed():
                get_element(driver, element).click()
                return
        except Exception:
            pass
        time.sleep(1)
    raise Exception(error_msg)

def wait_for_display(driver, element, timeout=30, error_msg="Element not displayed"):
    start_time = time.time()
    while time.time() - start_time <= timeout:
        try:
            if get_element(driver, element).is_displayed():
                return
        except Exception:
            pass
        time.sleep(1)
    raise Exception(error_msg)

def search_and_add_location(driver, location):
    get_element(driver, search_input_weather).send_keys(location)
    driver.press_keycode(66)
    wait_for_display_and_click(driver, result_weather, 30, f"Timeout: '{location}' result not found")
    wait_for_display(driver, weather_nav_bar, 30, "Timeout: Weather detail page not loaded")
    wait_until_isenable(driver, weather_location_icon, 60)
    get_element(driver, weather_add_location).click()

def tc1_aiqem_21212(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-21212"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 도시 삭제 - 0003"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)

    try:
        home_button(driver)
        tap_coordinate(driver, *WEATHER_WIDGET)

        # Step 1: Search and open "New Delhi"
        remarks = 'Weather App is not opened'
        assert get_element(driver, search_input_weather).is_displayed()
        get_element(driver, search_input_weather).send_keys('New Delhi')
        driver.press_keycode(66)

        wait_for_display_and_click(driver, result_weather, 30, "Timeout: Weather search result not found")
        wait_for_display(driver, weather_nav_bar, 30, "Timeout: Weather detail page not loaded")
        wait_until_isenable(driver, weather_location_icon, 60)

        get_element(driver, weather_location_icon).click()
        get_element(driver, weather_delete_icon).click()
        get_element(driver, weather_delete_button).click()
        assert get_element(driver, search_input_weather).is_displayed()

        # Step 2: Add locations
        search_and_add_location(driver, "Mumbai")
        search_and_add_location(driver, "Kolkata")

        get_element(driver, search_input_weather).send_keys('New Delhi')
        driver.press_keycode(66)

        wait_for_display_and_click(driver, result_weather, 30, "Timeout: Weather search result not found")
        wait_for_display(driver, weather_nav_bar, 30, "Timeout: Weather detail page not loaded")
        wait_until_isenable(driver, weather_location_icon, 60)

        # search_and_add_location(driver,'Chennai')
        get_element(driver, weather_location_icon).click()
        get_element(driver, weather_delete_icon).click()
        get_element(driver,weather_select_all).click()
        get_element(driver, weather_delete_button).click()
        assert get_element(driver, search_input_weather).is_displayed()
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_14714(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-14714"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try:
        remarks = 'City was not added or verification failed.'
        verify_action(
            prompt_title='Verify City Addition',
            prompt_message='Please add a city . Click "Yes"  after adding a city.',
            failure_message='City was not added or verification failed.'
        )
        time.sleep(2)
        home_button(driver)
        # turning off wi-fi
        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 200)

        get_element(driver, network_and_internet).click()
        remarks = "Network & internet Page has not opened"
        assert get_element(driver, network_and_internet_head).is_displayed()

        remarks = 'Internet or private dns options is not displayed'
        assert get_element(driver, internet).is_displayed()
        assert get_element(driver, private_dns).is_displayed()

        get_element(driver, internet).click()
        if get_element(driver,wifi_button).get_attribute('checked') == 'true':
            get_element(driver,wifi_button).click()

        home_button(driver)
        tap_coordinate(driver, *WEATHER_WIDGET)
        get_element(driver,weather_update_icon).click()
        expected_toast = 'Network unavailable'
        toast_element = verify_toast_message(driver,expected_toast)
        if toast_element :
            print(f"Toast appeared: {toast_element.text}")
            remarks = f"Toast displayed: {expected_toast}"
            test_result = "Pass"

        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 200)

        get_element(driver, network_and_internet).click()
        remarks = "Network & internet Page has not opened"
        assert get_element(driver, network_and_internet_head).is_displayed()

        remarks = 'Internet or private dns options is not displayed'
        assert get_element(driver, internet).is_displayed()
        assert get_element(driver, private_dns).is_displayed()

        get_element(driver, internet).click()
        if get_element(driver, wifi_button).get_attribute('checked') == 'false' :
            get_element(driver, wifi_button).click()
        time.sleep(3)
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception,InvalidSessionIdException) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")

def tc1_aiqem_14400(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-14400"
    print(f"Entering {tc_id}")
    tc_title = "TC - Weather - Permission"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)
    try :
        verify_action(
            prompt_title='Verify City Addition',
            prompt_message='Please add a city . Click "Yes"  after adding a city.',
            failure_message='City was not added or verification failed.'
        )
        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 600)
        get_element(driver, settings_apps).click()
        remarks = "Failed to open Settings > Apps"
        assert get_element(driver, all_apps).is_displayed()
        get_element(driver,all_apps).click()
        get_element(driver,all_apps_options).click()
        get_element(driver,show_system).click()
        get_element(driver,search_settings).click()
        get_element(driver, search_input_weather).send_keys('Weather Service')
        remarks = "Weather Service app not found"
        assert get_element(driver, weather_services).is_displayed()
        get_element(driver,weather_services).click()
        get_element(driver,weather_services_permission).click()
        get_element(driver,weather_location).click()
        get_element(driver,dont_allow).click()
        home_button(driver)
        tap_coordinate(driver, 1714, 281)
        wait_until_isenable(driver, weather_location_icon, 60)
        get_element(driver, weather_add_location).click()
        get_element(driver,current_location).click()
        time.sleep(1)
        remarks = "Location consent not shown"
        assert get_element(driver, current_location_consent).is_displayed() is True
        get_element(driver, button_1).click()
        time.sleep(1)
        remarks = "Weather Service Location permission dialog not opened"
        assert get_element(driver,current_location_pop_up).is_displayed() is True
        get_element(driver,while_using_the_app).click()
        get_element(driver,button_1).click()
        get_element(driver,allow_all_the_time).click()
        get_element(driver,top_back_button).click()
        wait_for_display(driver, weather_nav_bar, 30, "Timeout: Weather detail page not loaded")
        remarks = 'Current location not added successfully'
        assert get_element(driver,current_location_icon).is_displayed() is True
        test_result = "Pass"
        remarks = "Working Fine"
    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError,Exception) :
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")
    finally :
        home_button(driver)
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_13726(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-13726"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try:
        home_button(driver)
        tap_coordinate(driver,*VOLUME_BUTTON)
        verify_action(
            prompt_title='Volume Bar Visibility',
            prompt_message='Please verify that the volume bar is visible. Click "Yes" if you see it.',
            failure_message='Volume bar not visible.'
        )
        time.sleep(2)
        tap_coordinate(driver, *VOLUME_BUTTON)
        drag_by_coordinates(driver, *VOLUME_SLIDER_LEFT, *VOLUME_SLIDER_RIGHT, 1000)
        remarks = 'Volume bar progress did not increase or is not visible.'
        verify_action(
            prompt_title='Volume Bar Progress Increased',
            prompt_message='Please verify that the volume bar progress has increased. Click "Yes" if you see it.',
            failure_message='Volume bar progress did not increase or is not visible.'
        )
        remarks = 'Button sound was not heard or did not play.'
        verify_action(
            prompt_title='Button Sound Playback',
            prompt_message='Please verify that the button sound is played. Click "Yes" if you heard it.',
            failure_message='Button sound was not heard or did not play.'
        )
        time.sleep(2)
        tap_coordinate(driver,*VOLUME_BUTTON)
        drag_by_coordinates(driver, *VOLUME_SLIDER_RIGHT, *VOLUME_SLIDER_LEFT, 1000)
        remarks='Volume bar progress did not decreases or is not visible.'
        verify_action(
            prompt_title='Volume Bar Progress decreased',
            prompt_message='Please verify that the volume bar progress has decreased. Click "Yes" if you see it.',
            failure_message='Volume bar progress did not decreases or is not visible.'
        )
        remarks = 'Button sound was not heard or did not play.'
        verify_action(
            prompt_title='Button Sound Playback',
            prompt_message='Please verify that the button sound is played. Click "Yes" if you heard it.',
            failure_message='Button sound was not heard or did not play.'
        )
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")

def tc1_aiqem_13727(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-13727"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try:
        home_button(driver)
        tap_coordinate(driver, *VOLUME_BUTTON)
        verify_action(
            prompt_title='Volume Bar Visibility',
            prompt_message='Please verify that the volume bar is visible. Click "Yes" if you see it.',
            failure_message='Volume bar not visible.'
        )
        time.sleep(2)
        tap_coordinate(driver, *VOLUME_BUTTON)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        verify_action(
            prompt_title='Volume Bar Progress Increased',
            prompt_message='Please verify that the volume bar progress has increased. Click "Yes" if you see it.',
            failure_message='Volume bar progress did not increase or is not visible.'
        )
        remarks = 'Button sound was not heard or did not play.'
        verify_action(
            prompt_title='Button Sound Playback',
            prompt_message='Please verify that the button sound is played. Click "Yes" if you heard it.',
            failure_message='Button sound was not heard or did not play.'
        )
        time.sleep(3)
        tap_coordinate(driver, *VOLUME_BUTTON)
        tap_coordinate(driver,*VOLUME_SLIDER_MINUS)
        tap_coordinate(driver,*VOLUME_SLIDER_MINUS)
        verify_action(
            prompt_title='Volume Bar Progress decreased',
            prompt_message='Please verify that the volume bar progress has decreased. Click "Yes" if you see it.',
            failure_message='Volume bar progress did not decreases or is not visible.'
        )
        remarks = 'Button sound was not heard or did not play.'
        verify_action(
            prompt_title='Button Sound Playback',
            prompt_message='Please verify that the button sound is played. Click "Yes" if you heard it.',
            failure_message='Button sound was not heard or did not play.'
        )

        # tap_coordinate(driver, 1603, 1002)
        # long_press(driver, x=1831, y=892, duration_ms=2000)
        #
        # tap_coordinate(driver, 1603, 1002)
        # tap_coordinate(driver, 1603, 1002)
        # long_press(driver, x=1118, y=892, duration_ms=2000)

        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_13724(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-13724"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try:
        home_button(driver)
        tap_coordinate(driver, *VOLUME_BUTTON)
        verify_action(
            prompt_title='Volume Bar Visibility',
            prompt_message='Please verify that the volume bar is visible. Click "Yes" if you see it.',
            failure_message='Volume bar not visible.'
        )
        time.sleep(3)
        tap_coordinate(driver, *VOLUME_BUTTON)
        # volume 0
        tap_coordinate(driver,*VOLUME_SLIDER_LEVEL1)
        tap_coordinate(driver, *VOLUME_SLIDER_MINUS)
        # tap 7
        time.sleep(3)
        tap_coordinate(driver, *VOLUME_BUTTON)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        remarks='Ring & Notification volume bar with 7 levels is not visible.'
        verify_action(
            prompt_title='Ring & Notification Volume Levels',
            prompt_message='Please verify that the Ring & Notification volume bar is displayed with 7 levels. Click "Yes" if you see it.',
            failure_message='Ring & Notification volume bar with 7 levels is not visible.'
        )

        time.sleep(3)
        tap_coordinate(driver, *VOLUME_BUTTON)
        # volume 0
        tap_coordinate(driver, *VOLUME_SLIDER_LEVEL1)
        tap_coordinate(driver, *VOLUME_SLIDER_MINUS)
        time.sleep(3)
        tap_coordinate(driver, *VOLUME_BUTTON)
        tap_coordinate(driver, *VOLUME_SLIDER_PLUS)
        tap_coordinate(driver,*VOLUME_SLIDER_PLUS)
        remarks = 'Volume bar progress did not increase or is not visible.'
        verify_action(
            prompt_title='Volume Bar Progress Increased',
            prompt_message='Please verify that the volume bar progress has increased. Click "Yes" if you see it.',
            failure_message='Volume bar progress did not increase or is not visible.'
        )
        remarks = 'Button sound was not heard or did not play.'
        verify_action(
            prompt_title='Button Sound Playback',
            prompt_message='Please verify that the button sound is played. Click "Yes" if you heard it.',
            failure_message='Button sound was not heard or did not play.'
        )
        time.sleep(3)

        tap_coordinate(driver, *VOLUME_BUTTON)
        time.sleep(1)
        long_press(driver, *VOLUME_SLIDER_PLUS , duration_ms=2000)
        verify_action(
            prompt_title='Volume Slider Increase',
            prompt_message='Please verify that the Ring & Notification volume slider bar size increases continuously. Click "Yes" if it does.',
            failure_message='Volume slider did not increase continuously or is not visible.'
        )

        time.sleep(5)
        tap_coordinate(driver, *VOLUME_BUTTON)
        time.sleep(1)
        long_press(driver, *VOLUME_SLIDER_MINUS, duration_ms=2000)
        verify_action(
            prompt_title='Volume Slider Decrease',
            prompt_message='Please verify that the Ring & Notification volume slider bar size decreases continuously. Click "Yes" if it does.',
            failure_message='Volume slider did not decrease continuously or is not visible.'
        )

        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_13723(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-13723"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try:
        home_button(driver)
        tap_coordinate(driver, *BRIGHTNESS_BUTTON)
        verify_action(
            prompt_title='Brightness Bar Visibility',
            prompt_message='Please verify that the Brightness bar is visible. Click "Yes" if you see it.',
            failure_message='Brightness bar not visible.'
        )
        time.sleep(3)
        tap_coordinate(driver, *BRIGHTNESS_BUTTON)
        drag_by_coordinates(driver,*BRIGHTNESS_SLIDER_LEFT,*BRIGHTNESS_SLIDER_RIGHT,1000)
        remarks = 'Brightness bar progress did not increase or is not visible.'
        verify_action(
            prompt_title='Brightness Bar Progress Increased',
            prompt_message='Please verify that the brightness bar progress has increased. Click "Yes" if you see it.',
            failure_message='Brightness bar progress did not increase or is not visible.'
        )
        time.sleep(5)
        tap_coordinate(driver, *BRIGHTNESS_BUTTON)
        drag_by_coordinates(driver, *BRIGHTNESS_SLIDER_RIGHT,*BRIGHTNESS_SLIDER_LEFT, 1000)

        verify_action(
            prompt_title='Brightness Bar Progress decreased',
            prompt_message='Please verify that the brightness bar progress has decreased. Click "Yes" if you see it.',
            failure_message='Brightness bar progress did not decreases or is not visible.'
        )
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception,InvalidSessionIdException) as e:
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally:
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_14173(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count

    print("Entering AIQEM-14173")

    tc_id = "AIQEM-14173"

    tc_title = "TC - Settings - Accessibility - 0004"

    start_time = time.time()

    global remarks, test_result, driver

    driver_init(device_id)

    try :

        startApp(driver, 'cooktop')

        scroll_down_p1(driver, 300)

        scroll_down_p1(driver, 300)

        get_element(driver, accessbility).click()

        get_element(driver, text_and_display).click()

        remarks = 'Toggle is already ON'

        if get_element(driver, bold_and_text_toggle).get_attribute('checked') == 'false' :
            get_element(driver, bold_and_text_toggle).click()

        verify_action(

            prompt_title='Bold Text Enabled',

            prompt_message='Please verify that Bold Text is Enabled or not. Click "Yes" if you see it.',

            failure_message='Not Enabled.'

        )

        test_result = "Pass"

        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :

        logging.info("Actual Result : " + remarks)

        logging.info("Test Result : " + test_result)

        logging.info("***** END *****")

    finally :

        home_button(driver)

        driver.quit()

        end_time = time.time()

        time_duration = round((end_time - start_time), 2)

        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)

        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])

        print("Leaving AIQEM-14123")


def tc1_aiqem_13399(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count

    print("Entering AIQEM-13399")

    tc_id = "AIQEM-13399"

    tc_title = "TC -  ArtCool Cover screen_Settings - Preview - 0001"

    start_time = time.time()

    global remarks, test_result, driver

    driver_init(device_id)

    try :

        startApp(driver, 'cooktop')
        toggle_status = get_element(driver, cover_screen_toggle).get_attribute('checked')
        if toggle_status == 'false' :
            get_element(driver, cover_screen_toggle).click()
        get_element(driver,cover_screen_previewbutton).click()
        verify_action(
            prompt_title='Cover screen',
            prompt_message='Please verify that cover screen is visible, Click yes if cover is visible',
            failure_message='Coverscreen is not visible'
        )
        time.sleep(3)
        get_element(driver,cover_screen_main_page).click()
        # tap_coordinate(driver, 1105, 14)
        # time.sleep(3)
        test_result = "Pass"
        remarks = "Working Fine"
    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :

        logging.info("Actual Result : " + remarks)

        logging.info("Test Result : " + test_result)

        logging.info("***** END *****")

    finally :
        home_button(driver)
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])

        print("Leaving AIQEM-13399")


def tc1_aiqem_13903(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count
    tc_id = "AIQEM-13903"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try :

        verify_action(
            prompt_title='Verify City Addition',
            prompt_message='Please verify that a city has been added. Click "Yes" to confirm.',
            failure_message='City was not added or verification failed.'
        )
        home_button(driver)

        tap_coordinate(driver, *WEATHER_WIDGET)
        wait_until_isenable(driver, weather_location_icon, 60)
        get_element(driver, weather_location_icon).click()
        # get_element(driver, weather_location_icon).click()
        assert get_element(driver, weather_location_screen_check).is_displayed() is True
        city = get_element(driver, weather_first_city).get_attribute('text')
        get_element(driver, weather_first_city).click()
        wait_until_isenable(driver, weather_location_icon, 60)
        verify_city = get_element(driver,weather_city_verification).get_attribute('text')
        if city != verify_city:
            remarks = 'City transition is not matching'
        assert get_element(driver,weather_cel).is_displayed() is True
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e :
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally :
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_13898(sl_no, iterate_count, device_id):
    iteration_count = iterate_count
    tc_id = "AIQEM-13898"
    print(f"Entering {tc_id}")
    tc_title = "TC - Art Cool Weather - 새로고침 - 네트워크 에러 - 0001"
    start_time = time.time()

    global remarks, test_result, driver
    driver_init(device_id)

    try :

        verify_action(
            prompt_title='Verify City Addition',
            prompt_message='Please verify that 2 or more cities have been added including Current Location. Click "Yes" to confirm.',
            failure_message='City was not added or verification failed.'
        )
        home_button(driver)

        tap_coordinate(driver, *WEATHER_WIDGET)
        wait_until_isenable(driver, weather_location_icon, 60)
        get_element(driver, weather_location_icon).click()
        remarks = 'Weather Location screen is not available'
        assert get_element(driver, weather_location_screen_check).is_displayed() is True
        remarks = 'Weather add location icon is not displaying'
        assert get_element(driver, weather_add_location_icon).is_displayed() is True
        remarks = 'Weather delete icon is not displaying'
        assert get_element(driver, weather_delete_icon).is_displayed() is True
        remarks = 'Weather current location icon is not displaying'
        assert get_element(driver, weather_current_location_icon).is_displayed() is True
        remarks = 'Weather first city is not displaying'
        assert get_element(driver, weather_first_city).is_displayed() is True
        remarks = 'Weather region is not displaying'
        assert get_element(driver, weather_region).is_displayed() is True
        remarks = 'Weather temperature is not displaying'
        assert get_element(driver, weather_temperature).is_displayed() is True
        remarks = 'Weather temperature max and minimum is not displaying'
        assert get_element(driver, weather_temp_max_min).is_displayed() is True
        remarks = 'Weather sequence icon is not displaying'
        assert get_element(driver, weather_sequence).is_displayed() is True
        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError, Exception) as e :
        test_result = "Fail"
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")

    finally :
        home_button(driver)
        driver.quit()
        time_duration = round((time.time() - start_time), 2)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print(f"Leaving {tc_id}")


def tc1_aiqem_13788(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count

    print("Entering AIQEM-13788")

    tc_id = "AIQEM-13788"

    tc_title = "TC -  SystemUI - Auto-restart_Set the day to restart system - 0001"

    start_time = time.time()

    global remarks, test_result, driver

    driver_init(device_id)

    try :
        startApp(driver,'cooktop')
        scroll_down_p1(driver,300)
        scroll_down_p1(driver,300)
        get_element(driver,system).click()
        get_element(driver,reset_option).click()
        get_element(driver,auto_restart).click()
        get_element(driver, auto_restart_toggle).click()
        if get_element(driver,auto_restart_toggle).get_attribute('checked') == 'true':
            get_element(driver,auto_restart_toggle).click()
        remarks = "Master switch status is not changing"
        assert get_element(driver, auto_restart_toggle).get_attribute('checked') == 'false'
        if get_element(driver,auto_restart_toggle).get_attribute('checked') == 'false':
            get_element(driver,auto_restart_toggle).click()
        remarks = "Master switch status is not changing"
        assert get_element(driver, auto_restart_toggle).get_attribute('checked') == 'true'

        get_element(driver,auto_restart_days).click()
        verify_action(
            prompt_title='Verify Day of Week Menu',
            prompt_message='Check if the day of the week menu is displayed with all days: Monday to Sunday.',
            failure_message='One or more days in the week menu are missing or not displayed properly.'
        )
        verify_action(
            prompt_title='Verify Selected Days of the Week',
            prompt_message='Randomly tap on days of the week and verify that the selected days are displayed correctly.',
            failure_message='Selected days are not displayed as expected after tapping.'
        )

        get_element(driver,auto_restart_time).click()
        remarks = 'Time Picker is not displayed'
        assert get_element(driver,set_time).is_displayed() is True
        verify_action(
            prompt_title='Verify Time Selection',
            prompt_message='Set a random time and tap OK. Check if the selected time is displayed correctly.',
            failure_message='The selected time was not displayed after confirmation.'
        )
        time.sleep(3)
        verify_action(
            prompt_title='Verify Time Selection',
            prompt_message='Check the Selected time is displayed . Click "Yes" to confirm.',
            failure_message='The selected time was not displayed after confirmation.'
        )
        # get_element(driver,save_ssid).click()

        # print(get_element(driver,set_time_am_pm).get_attribute('text') )


        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :

        logging.info("Actual Result : " + remarks)

        logging.info("Test Result : " + test_result)

        logging.info("***** END *****")

    finally :

        home_button(driver)

        driver.quit()

        end_time = time.time()

        time_duration = round((end_time - start_time), 2)

        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)

        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])

        print("Leaving AIQEM-13788")


def tc1_aiqem_13787(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count
    print("Entering AIQEM-13787")
    tc_id = "AIQEM-13787"
    tc_title = "TC - SystemUI - Auto-restart_Main screen - 0001"
    start_time = time.time()
    global remarks, test_result, driver
    driver_init(device_id)
    try :
        startApp(driver, 'cooktop')
        scroll_down_p1(driver, 300)
        scroll_down_p1(driver, 300)
        get_element(driver, system).click()
        get_element(driver, reset_option).click()
        get_element(driver, auto_restart).click()

        remarks = 'auto restart title is not displaying'
        assert get_element(driver, auto_restart_title).is_displayed() is True

        remarks = 'auto restart button is not displaying'
        assert get_element(driver, wifi_button).is_displayed() is True

        remarks = 'auto restart description is not displaying'
        assert get_element(driver, auto_restart_description).is_displayed() is True

        remarks = 'auto restart days is not displaying'
        assert get_element(driver, auto_restart_days).is_displayed() is True

        remarks = 'auto restart time is not displaying'
        assert get_element(driver, auto_restart_time).is_displayed() is True

        test_result = "Pass"
        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :
        logging.info("Actual Result : " + remarks)
        logging.info("Test Result : " + test_result)
        logging.info("***** END *****")
    finally :
        home_button(driver)
        driver.quit()
        end_time = time.time()
        time_duration = round((end_time - start_time), 2)
        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)
        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])
        print("Leaving AIQEM-13787")


def tc1_aiqem_13899(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count

    tc_id = "AIQEM-13899"
    print("Entering AIQEM-13899")
    tc_title = "TC - Art Cool Weather - Add City_Add Current Location- 0001"

    start_time = time.time()

    global remarks, test_result, driver

    driver_init(device_id)

    try :

        verify_action(

            prompt_title='Verify City Addition',

            prompt_message='Please verify that a city has been added. Click "Yes" to confirm.',

            failure_message='City was not added or verification failed.'

        )

        home_button(driver)

        # turning off wi-fi

        startApp(driver, 'cooktop')

        scroll_down_p1(driver, 200)

        get_element(driver, network_and_internet).click()

        remarks = "Network & internet Page has not opened"

        assert get_element(driver, network_and_internet_head).is_displayed()

        remarks = 'Internet or private dns options is not displayed'

        assert get_element(driver, internet).is_displayed()

        assert get_element(driver, private_dns).is_displayed()

        get_element(driver, internet).click()

        if get_element(driver, wifi_button).get_attribute('checked') == 'false' :
            get_element(driver, wifi_button).click()

        home_button(driver)

        tap_coordinate(driver, *WEATHER_WIDGET)

        wait_until_isenable(driver, weather_location_icon, 60)

        get_element(driver, weather_add_location).click()

        remarks = 'Enter a city and state is not displayed'

        assert get_element(driver, search_input_weather).get_attribute('text') == 'Enter a city and state'

        get_element(driver, search_input_weather).send_keys('Korea')

        remarks = 'Close icon is not displayed'

        assert get_element(driver, weather_input_close_button).is_displayed() is True

        get_element(driver, weather_input_close_button).click()

        remarks = 'Current location is not displayed'

        assert get_element(driver, current_location).is_displayed() is True

        test_result = "Pass"

        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :

        logging.info("Actual Result : " + remarks)

        logging.info("Test Result : " + test_result)

        logging.info("***** END *****")

    finally :

        home_button(driver)

        driver.quit()

        end_time = time.time()

        time_duration = round((end_time - start_time), 2)

        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)

        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])

        print(f"Leaving {tc_id}")


def tc1_aiqem_13906(sl_no, iterate_count, device_id) :
    iteration_count = iterate_count

    tc_id = "AIQEM-13906"

    tc_title = "TC - Art Cool Weather - Add City_Add Current Location- 0001"

    start_time = time.time()

    global remarks, test_result, driver

    driver_init(device_id)



    try :
        home_button(driver)

        # turning off wi-fi

        startApp(driver, 'cooktop')

        scroll_down_p1(driver, 200)

        get_element(driver, network_and_internet).click()

        remarks = "Network & internet Page has not opened"

        assert get_element(driver, network_and_internet_head).is_displayed()

        remarks = 'Internet or private dns options is not displayed'

        assert get_element(driver, internet).is_displayed()

        assert get_element(driver, private_dns).is_displayed()

        get_element(driver, internet).click()

        if get_element(driver, wifi_button).get_attribute('checked') == 'false' :
            get_element(driver, wifi_button).click()

        home_button(driver)

        verify_action(
            prompt_title='Verify City Addition',
            prompt_message='Added 1 or more cities excluding the current location.',
            failure_message='City was not added or verification failed.'
        )
        tap_coordinate(driver, *WEATHER_WIDGET)
        wait_until_isenable(driver, weather_location_icon, 60)
        get_element(driver, weather_add_location).click()
        get_element(driver, current_location).click()

        time.sleep(1)

        remarks = "Location consent not shown"

        assert get_element(driver, current_location_consent).is_displayed() is True

        get_element(driver, button_1).click()

        # verify_action(
        #     prompt_title='Verify Loading Screen',
        #     prompt_message='Adding... ,if visible , Click "Yes" to confirm.',
        #     failure_message='Loading screen or "Adding" text not displayed properly.'
        # )


        remarks = 'Adding... is not displayed'
        assert get_element(driver, weather_adding).get_attribute('text') == 'Adding...'
        time.sleep(3)
        wait_until_isenable(driver, weather_location_icon, 60)
        remarks = "Current Location not visible"
        assert get_element(driver,current_location_icon).is_displayed() is True

        test_result = "Pass"

        remarks = "Working Fine"

    except (NoSuchElementException, ElementNotVisibleException, KeyboardInterrupt, AssertionError) :

        logging.info("Actual Result : " + remarks)

        logging.info("Test Result : " + test_result)

        logging.info("***** END *****")

    finally :

        home_button(driver)

        driver.quit()

        end_time = time.time()

        time_duration = round((end_time - start_time), 2)

        # print("--- Time Duration in Seconds-> %.2f ---" % time_duration)

        p_table.add_row([sl_no, tc_id, tc_title, test_result, iteration_count, time_duration, remarks])

        print(f"Leaving {tc_id}")


# tc1_aiqem_15246(1,1,1)
# tc1_aiqem_23392(1,1,1)
# tc1_aiqem_21212(1,1,1)
tc1_aiqem_14714(1,1,1) # Without Internet
# tc1_aiqem_14400(1,1,1,)
# tc1_aiqem_13727(1,1,1,)
# tc1_aiqem_13726(1,1,1,)
# tc1_aiqem_13724(1,1,1,)
# tc1_aiqem_13723(1,1,1,)
# tc1_aiqem_14173(1,1,1)
# AIQEM-13726
# tc1_aiqem_13399(1,1,1)
# tc1_aiqem_13903(1,1,1)
# tc1_aiqem_13898(1,1,1)
# tc1_aiqem_13787(1,1,1)
# tc1_aiqem_13899(1,1,1)
# tc1_aiqem_13906(1,1,1)
# tc1_aiqem_13788(1,1,1)
print(p_table)
