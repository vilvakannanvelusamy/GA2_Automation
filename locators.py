from appium.webdriver.common.appiumby import AppiumBy

# Settings > Network & Internet
network_and_internet = [AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Network & internet")']
network_and_internet_head = [AppiumBy.XPATH,
                             '//android.view.ViewGroup[@resource-id="com.android.settings:id/action_bar"]/android'
                             '.widget.TextView[@text="Network & internet"]']
internet = [AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Internet")']
private_dns = [AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Private DNS")']

wifi_button = [AppiumBy.XPATH,'//android.widget.Switch[@resource-id="android:id/switch_widget"]']

add_network = [AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Add network")']

ssid = [AppiumBy.XPATH,'//android.widget.EditText[@resource-id="com.android.settings:id/ssid"]']

security_tap = [AppiumBy.XPATH,'//android.widget.Spinner[@resource-id="com.android.settings:id/security"]']

security_tap_pop_up = [AppiumBy.XPATH,'//android.widget.ListView']

security_tap_NONE = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="None"]']

security_tap_Enhanced_Open = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Enhanced Open"]']

security_tap_WEP = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="WEP"]']
#
security_tap_WPA_WPA2_Personal = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="WPA/WPA2-Personal"]']
security_tap_WPA3_Personal = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="WPA3-Personal"]']
# security_tap_WPA3_Personal = [AppiumBy.XPATH,'//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="WPA3-Personal"]']

security_tap_password = [AppiumBy.XPATH,'//android.widget.EditText[@resource-id="com.android.settings:id/password"]']
#
save_ssid = [AppiumBy.XPATH,'//android.widget.Button[@resource-id="android:id/button1"]']


# Owner Manual
owner_manual = [AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Instructions on how to install and use the product")']
web_page_header = [AppiumBy.XPATH,'//android.widget.TextView[@text="ONLINE OWNER’S MANUAL"]']

# Weather - System UI
weather = [AppiumBy.XPATH,'//com.android.launcher3.widget.LauncherAppWidgetHostView[@content-desc="Today Background Weather"]']

search_input_weather = [AppiumBy.XPATH,'//android.widget.AutoCompleteTextView[@resource-id="android:id/search_src_text"]']
result_weather = [AppiumBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.lge.sizechangable.weather.platform:id/item_content"]']
weather_nav_bar = [AppiumBy.XPATH,'//android.view.ViewGroup[@resource-id="com.lge.sizechangable.weather:id/weather_activity_detail_tool_bar"]/android.widget.LinearLayout/android.widget.LinearLayout']
weather_location_icon =[AppiumBy.XPATH,'//android.widget.ImageView[@content-desc="Locations"]']
weather_delete_icon = [AppiumBy.XPATH,'//android.widget.TextView[@content-desc="Delete"]']
first_weather_location = [AppiumBy.XPATH,'(//android.widget.CheckBox[@resource-id="com.lge.sizechangable.weather:id/weather_activity_list_checkbox"])[1]']
weather_delete_button = [AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.lge.sizechangable.weather:id/weather_activity_delete_button_done"]']
weather_add_location = [AppiumBy.XPATH,'//android.widget.ImageView[@content-desc="Add"]']
weather_select_all = [AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("com.lge.sizechangable.weather:id/weather_activity_delete_actionbar_select_all_checkbox")']
weather_update_icon = [AppiumBy.XPATH,'//android.widget.ImageView[@content-desc="Update now"]']
#

# Apps Location
settings_apps = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="android:id/title" and @text="Apps"]']
all_apps = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="android:id/title" and @text="All apps"]']
all_apps_options = [AppiumBy.XPATH,'//android.widget.ImageButton[@content-desc="More options"]']
show_system = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="android:id/title" and @text="Show system"]']
search_settings = [AppiumBy.XPATH,'//android.widget.TextView[@content-desc="Search settings"]']
search_settings_input = [AppiumBy.XPATH,'//android.widget.AutoCompleteTextView[@resource-id="android:id/search_src_text"]']
weather_services = [AppiumBy.XPATH,'//android.widget.TextView[@content-desc="Weather Service"]']
weather_services_permission = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="android:id/title" and @text="Permissions"]']
weather_location = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="android:id/title" and @text="Location"]']
dont_allow = [AppiumBy.XPATH,'//android.widget.RadioButton[@resource-id="com.android.permissioncontroller:id/deny_radio_button"]']
current_location = [AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.lge.sizechangable.weather.platform:id/findcity_btn_current_location"]']
current_location_consent = [AppiumBy.XPATH,'/hierarchy/android.widget.FrameLayout']

current_location_pop_up = [AppiumBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.android.permissioncontroller:id/grant_dialog"]']
while_using_the_app = [AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.android.permissioncontroller:id/permission_allow_foreground_only_button"]']
allow_all_the_time = [AppiumBy.XPATH,'//android.widget.RadioButton[@resource-id="com.android.permissioncontroller:id/allow_always_radio_button"]']
top_back_button = [AppiumBy.XPATH,'//android.widget.ImageButton[@content-desc="Back"]']
current_location_icon = [AppiumBy.XPATH,'//android.widget.ImageView[@content-desc="Current location"]']
# Common
button_1 = [AppiumBy.XPATH,'//android.widget.Button[@resource-id="android:id/button1"]']

#
accessbility = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Accessibility"]']
text_and_display = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Text and display"]']
bold_and_text_toggle = [AppiumBy.XPATH,'(//android.widget.Switch[@resource-id="android:id/switch_widget"])[1]']

cover_screen_toggle = [AppiumBy.XPATH, '//android.widget.Switch[@resource-id="android:id/switch_widget"]']

cover_screen_previewbutton = [AppiumBy.XPATH, '//android.widget.TextView[@content-desc="Run CoverScreen"]']
cover_screen_main_page = [AppiumBy.XPATH,'//android.widget.ImageView[@resource-id="com.lge.coverscreen.wallpaper:id/dreamex_view"]']

weather_location_screen_check=[AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/toolbar_text"]']
weather_first_city=[AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/list_item_city"]']

weather_city_verification = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/weather_activity_detail_city_name"]']
weather_cel = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/weather_activity_detail_current_temp_unit"]']

weather_current_location_icon = [AppiumBy.XPATH,'//android.widget.ImageView[@resource-id="com.lge.sizechangable.weather:id/list_item_current_image"]']
weather_region = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/list_item_country"]']
weather_temperature = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/list_item_current_temp"]']
weather_temp_max_min = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather:id/list_item_h_temp"]']
weather_sequence = [AppiumBy.XPATH,'(//android.widget.ImageView[@content-desc="Rearrange locations"])']
weather_add_location_icon = [AppiumBy.XPATH,'//android.widget.TextView[@content-desc="Add"]']

system = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="System"]']

reset_option = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Reset options"]']

auto_restart = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Auto-restart"]']

auto_restart_title = [AppiumBy.XPATH, '//android.widget.TextView[@text="Auto-restart"]']

auto_restart_toggle = [AppiumBy.XPATH, '//android.widget.Switch[@resource-id="android:id/switch_widget"]']

auto_restart_description = [AppiumBy.XPATH,
                            '//android.widget.TextView[@resource-id="android:id/title" and @text="Automatically restart your device within one hour of the set time.\n\nAny unsaved data and notifications, including badges, will be cleared, and some features may be unavailable after a restart. Make sure you save what your are doing before the set time.\n\nAuto-restart will not restart if the device is in use."]']

auto_restart_days = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Days"]']

auto_restart_time = [AppiumBy.XPATH, '//android.widget.TextView[@resource-id="android:id/title" and @text="Time"]']

auto_restart_daybutton = [AppiumBy.XPATH,
                          '//androidx.recyclerview.widget.RecyclerView[@resource-id="com.android.settings:id/recycler_view"]/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.RelativeLayout']

time_hour_down = [AppiumBy.XPATH,'(//android.widget.ImageButton[@resource-id="com.android.settings:id/smartd_next_number"])[1]']
time_minute_down = [AppiumBy.XPATH,'(//android.widget.ImageButton[@resource-id="com.android.settings:id/smartd_next_number"])[2]']

set_time_am_pm = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.android.settings:id/smartd_text1"']
selected_time_minute = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.android.settings:id/smartd_text1"]']

set_time_am_up = [AppiumBy.XPATH,'(//android.widget.ImageButton[@resource-id="com.android.settings:id/smartd_previous_number"])[3]']
set_time_pm_down = [AppiumBy.XPATH,'(//android.widget.ImageButton[@resource-id="com.android.settings:id/smartd_next_number"])[3]']
set_time = [AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.android.settings:id/alertTitle"]']

weather_input_close_button = [AppiumBy.XPATH,'//android.widget.ImageView[@content-desc="Clear query"]']

weather_adding =[AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.lge.sizechangable.weather.platform:id/findcity_tv_progress_text"]']