

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

# =====================
# DRIVER SETUP
# =====================

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "emulator-5554"
options.app = "/Users/jv3ck/Desktop/Appium-Projects/mda-2.2.0-25.apk"
options.no_reset = False

print("Starting Appium driver")
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(5)



# =====================
# LOGIN FLOW
# =====================

driver.find_element(AppiumBy.ACCESSIBILITY_ID, "View menu").click()
time.sleep(2)

driver.find_element(
    AppiumBy.XPATH,
    '//android.widget.TextView[@content-desc="Login Menu Item"]'
).click()
time.sleep(2)

username = driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/nameET"
)
username.send_keys("standard_user")

password = driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/passwordET"
)
password.send_keys("secret_sauce")

driver.find_element(
    AppiumBy.ACCESSIBILITY_ID,
    "Tap to login with given credentials"
).click()
print("Login successful")
time.sleep(3)



# =====================
# ADD PRODUCT TO CART
# =====================

#Select product
packback = driver.find_element(AppiumBy.XPATH, '(//android.widget.ImageView[@content-desc="Product Image"])[1]')
packback.click()
print("Clicked on the product image.")
time.sleep(5)

# Add to cart

add_to_cart_button = driver.find_element(AppiumBy.XPATH, '//android.widget.Button[@content-desc="Tap to add product to cart"]')
add_to_cart_button.click()
time.sleep(5)   
print("Added product to cart.")

# Click Cart button 
cart_button = driver.find_element(AppiumBy.XPATH, '//android.widget.ImageView[@content-desc=\"Displays number of items in your cart\"]')
assert cart_button.is_displayed(), "Cart button is not displayed"
cart_button.click()
time.sleep(3)

driver.find_element(
    AppiumBy.ACCESSIBILITY_ID,
    "Confirms products for checkout"
).click()
time.sleep(2)

customer_info_title = driver.find_element(
    AppiumBy.XPATH, '//android.widget.TextView[@resource-id="com.saucelabs.mydemoapp.android:id/checkoutTitleTV"]'
)
assert customer_info_title.is_displayed(), "Customer Info screen not loaded"




# =========================
# CHECKOUT – CUSTOMER INFO
# =========================

#Full name
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/fullNameET"
).send_keys("Test User")

#Adress line1
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/address1ET"
).send_keys("Main Street 1")


#City
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/cityET"
).send_keys("Bucharest")


#State
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/stateET"
).send_keys("RO")


#Zip Code
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/zipET"
).send_keys("010101")


#Country
driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/countryET"
).send_keys("Romania")
time.sleep(3)
print("Customer information entered successfully")
time.sleep(3)




# =====================
#  Payment Button
# =====================

payment_button = driver.find_element(
    AppiumBy.ACCESSIBILITY_ID,
    "Saves user info for checkout"
)
payment_button.click()
time.sleep(3)
print("Navigated to Payment Info screen successfully")
time.sleep(3)


# =====================
# CHECKOUT OVERVIEW
# =====================

overview_title = driver.find_element(
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/enterPaymentTitleTV"
)
assert overview_title.is_displayed(), "Checkout Overview not displayed"

print("Checkout overview loaded")


try:
    # --- FORMULAR PLATA ---
    full_name = driver.find_element(AppiumBy.XPATH,'//android.widget.EditText[@resource-id="com.saucelabs.mydemoapp.android:id/nameET"]')
    full_name.click()
    full_name.send_keys("Test User")
    
    card_number = driver.find_element(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    card_number.send_keys("1234567890123456")
    
    exp_date = driver.find_element(AppiumBy.ID,'com.saucelabs.mydemoapp.android:id/expirationDateET')
    exp_date.send_keys("12/26")
    
    security_code = driver.find_element(AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/securityCodeET')
    security_code.send_keys("123")
    time.sleep(2)

    # --- HIDE KEYBOARD ---
    try:
        driver.hide_keyboard()
        print("⌨️ Keyboard hidden successfully")
    except:
        print("⚠️ No keyboard to hide")
    
    time.sleep(2)

    # --- REVIEW ORDER BUTTON ---
    review_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Saves payment info and launches screen to review checkout data")
    review_button.click()
    print("Navigated to Review screen successfully")
    time.sleep(3)

    # =====================
    # PLACE ORDER SCREEN
    # =====================
    # Acum suntem încă în TRY, deci se execută dacă totul e ok
    place_order_button = driver.find_element(AppiumBy.ID, 'com.saucelabs.mydemoapp.android:id/paymentBtn')
    place_order_button.click()
    print("👆 Clicked Place Order button")
    time.sleep(5)

    # =====================
    # ORDER CONFIRMATION
    # =====================
    confirmation_title = driver.find_element(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/thankYouTV")
    
    # Verificăm că textul "Thank you..." există
    assert confirmation_title.is_displayed(), "Confirmation message not found!"
    print("🎉 Order placed successfully – Test PASSED")

    # Continue Shopping
    continue_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID,'Tap to open catalog')
    continue_button.click()

except Exception as e:
    print(f"❌ An error occurred: {e}")

finally:
    print("🛑 Closing driver")
    driver.quit()







