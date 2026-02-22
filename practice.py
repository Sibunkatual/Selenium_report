from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# =============================================================================
# FUNCTION 1: setup_driver()
# Purpose: Initialize and configure the Chrome browser
# =============================================================================

def setup_driver():
    # Create a new Chrome browser instance
    driver = webdriver.Chrome()
    
    # Maximize the browser window to full screen
    driver.maximize_window()
    
    # Set implicit wait of 10 seconds
    driver.implicitly_wait(10)
    
    # Return the configured driver object
    return driver

# =============================================================================
# FUNCTION 2: login_to_amazon()
# Purpose: Login to Amazon account
# Parameters: driver, email/mobile, password
# =============================================================================

def login_to_amazon(driver, email, password):
    try:
        # Navigate to Amazon India
        driver.get("https://www.amazon.in")
        time.sleep(2)
        
        # Click on "Hello, Sign in" button to open login page
        # Wait for the sign-in button to be clickable
        sign_in_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "nav-link-accountList"))
        )
        sign_in_btn.click()
        time.sleep(2)
        
        print("Clicked on Sign In button")
        
        # Enter email or mobile number
        email_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "ap_email"))
        )
        email_field.clear()
        email_field.send_keys(email)
        
        print(f"Entered email/mobile: {email}")
        
        # Click Continue button
        continue_btn = driver.find_element(By.ID, "continue")
        continue_btn.click()
        time.sleep(2)
        
        print("Clicked Continue button")
        
        # Enter password
        password_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "ap_password"))
        )
        password_field.clear()
        password_field.send_keys(password)
        
        print("Entered password")
        
        # Click Sign-In button
        sign_in_submit = driver.find_element(By.ID, "signInSubmit")
        sign_in_submit.click()
        time.sleep(5)
        
        print("Clicked Sign In submit button")
        
        # Verify login by checking if user name appears
        try:
            user_name = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "nav-link-accountList-nav-line-1"))
            )
            if "Hello" in user_name.text:
                print(f"✓ Login successful! Welcome {user_name.text}")
                return True
            else:
                print("Login verification failed")
                return False
        except:
            print("⚠ Could not verify login status")
            return True  # Continue anyway
            
    except Exception as e:
        print(f"Error during login: {e}")
        return False

# =============================================================================
# FUNCTION 3: search_product()
# Purpose: Search for a product on Amazon
# Parameters: driver, product_name
# =============================================================================

def search_product(driver, product_name):
    try:
        # Find the search box
        search_box = driver.find_element(By.ID, "twotabsearchtextbox")
        
        # Clear any existing text
        search_box.clear()
        
        # Type the product name
        search_box.send_keys(product_name)
        
        # Press Enter to search
        search_box.send_keys(Keys.ENTER)
        
        # Wait for results to load
        time.sleep(3)
        
        print(f"✓ Searched for: {product_name}")
        return True
        
    except Exception as e:
        print(f"✗ Error in search: {e}")
        return False

# =============================================================================
# FUNCTION 4: filter_by_price()
# Purpose: Apply price range filter
# Parameters: driver, min_price, max_price
# =============================================================================

def filter_by_price(driver, min_price, max_price):
    try:
        # Find minimum price input box
        min_input = driver.find_element(By.ID, "low-price")
        
        # Find maximum price input box
        max_input = driver.find_element(By.ID, "high-price")
        
        # Enter minimum price
        min_input.send_keys(str(min_price))
        
        # Enter maximum price
        max_input.send_keys(str(max_price))
        
        # Click the Go button to apply filter
        submit_btn = driver.find_element(By.XPATH, "//input[@aria-label='Go - Submit price range']")
        submit_btn.click()
        
        # Wait for filtered results
        time.sleep(3)
        
        print(f"✓ Filtered by price: ₹{min_price} - ₹{max_price}")
        return True
        
    except Exception as e:
        print(f"✗ Error in filtering: {e}")
        return False

# =============================================================================
# FUNCTION 5: select_product()
# Purpose: Click on a specific product from search results
# Parameters: driver, product_index (default 1st product)
# =============================================================================

def select_product(driver, product_index=1):
    try:
        # Find all product cards on the page
        products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
        
        # Check if we have enough products
        if len(products) >= product_index:
            
            # Click on the product title (h2 tag)
            products[product_index - 1].find_element(By.TAG_NAME, "h2").click()
            
            # Wait for product page to load
            time.sleep(3)
            
            print(f"✓ Selected product at position: {product_index}")
            
            # Check if product opened in new tab
            windows = driver.window_handles
            
            # If new tab opened, switch to it
            if len(windows) > 1:
                driver.switch_to.window(windows[-1])
                print("✓ Switched to new tab")
            
            return True
        else:
            print(f"✗ Product index {product_index} out of range. Only {len(products)} products found.")
            return False
            
    except Exception as e:
        print(f"✗ Error selecting product: {e}")
        return False

# =============================================================================
# FUNCTION 6: get_product_details()
# Purpose: Extract product information
# Parameters: driver
# =============================================================================

def get_product_details(driver):
    try:
        # Get product title
        title = driver.find_element(By.ID, "productTitle").text
        
        # Get product price
        try:
            price = driver.find_element(By.CLASS_NAME, "a-price-whole").text
        except:
            price = "Price not available"
        
        # Get product rating (optional)
        try:
            rating = driver.find_element(By.CLASS_NAME, "a-icon-alt").get_attribute("textContent")
        except:
            rating = "No rating"
        
        # Store details in dictionary
        details = {
            "title": title,
            "price": price,
            "rating": rating
        }
        
        # Print formatted details
        print("\n" + "="*60)
        print("PRODUCT DETAILS:")
        print("="*60)
        print(f"Title  : {details['title']}")
        print(f"Price  : ₹{details['price']}")
        print(f"Rating : {details['rating']}")
        print("="*60 + "\n")
        
        return details
        
    except Exception as e:
        print(f"✗ Error getting product details: {e}")
        return None

# =============================================================================
# FUNCTION 7: add_to_cart()
# Purpose: Add product to shopping cart
# Parameters: driver
# =============================================================================

def add_to_cart(driver):
    try:
        # Wait for "Add to Cart" button to be clickable
        add_to_cart_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-button"))
        )
        
        # Click the button
        add_to_cart_btn.click()
        
        # Wait for confirmation
        time.sleep(3)
        
        # Check for success message
        try:
            success_msg = driver.find_element(By.XPATH, "//h1[contains(text(),'Added to Cart')]")
            if success_msg:
                print("✓ Product successfully added to cart!")
        except:
            print("✓ Product added to cart (confirmation not verified)")
        
        return True
        
    except Exception as e:
        print(f"✗ Error adding to cart: {e}")
        return False

# =============================================================================
# FUNCTION 8: view_cart()
# Purpose: Navigate to shopping cart and display items
# Parameters: driver
# =============================================================================

def view_cart(driver):
    try:
        # Click on cart icon
        cart_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "nav-cart"))
        )
        cart_btn.click()
        
        # Wait for cart page to load
        time.sleep(3)
        
        # Get cart count
        try:
            cart_count = driver.find_element(By.ID, "nav-cart-count").text
            print(f"\n✓ Cart opened. Total items: {cart_count}")
        except:
            print("\n✓ Cart opened")
        
        # Get all items in cart
        try:
            cart_items = driver.find_elements(By.XPATH, "//div[@data-name='Active Items']//span[@class='a-truncate-cut']")
            
            if cart_items:
                print("\nITEMS IN CART:")
                print("-" * 60)
                for i, item in enumerate(cart_items, 1):
                    print(f"{i}. {item.text}")
                print("-" * 60)
        except:
            print("Could not retrieve cart items")
        
        return True
        
    except Exception as e:
        print(f"✗ Error viewing cart: {e}")
        return False

# =============================================================================
# FUNCTION 9: logout_from_amazon()
# Purpose: Logout from Amazon account
# Parameters: driver
# =============================================================================

def logout_from_amazon(driver):
    try:
        # Hover over account menu
        account_menu = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nav-link-accountList"))
        )
        
        # Use ActionChains to hover (more reliable)
        from selenium.webdriver.common.action_chains import ActionChains
        actions = ActionChains(driver)
        actions.move_to_element(account_menu).perform()
        
        time.sleep(2)
        
        # Click Sign Out
        sign_out_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "nav-item-signout"))
        )
        sign_out_btn.click()
        
        time.sleep(3)
        
        print("✓ Successfully logged out from Amazon")
        return True
        
    except Exception as e:
        print(f"✗ Error during logout: {e}")
        return False

# =============================================================================
# FUNCTION 10: main_ecommerce()
# Purpose: Main function - orchestrates the entire automation flow
# =============================================================================

def main_ecommerce():
    # Setup browser
    print("\n" + "="*60)
    print("AMAZON AUTOMATION SCRIPT - WITH LOGIN")
    print("="*60 + "\n")
    
    driver = setup_driver()
    print("✓ Browser setup complete\n")
    
    # ========================
    # CONFIGURATION
    # ========================
    # ⚠️ REPLACE WITH YOUR CREDENTIALS
    EMAIL = "your_email@example.com"  # Enter your Amazon email/mobile
    PASSWORD = "your_password"         # Enter your Amazon password
    
    PRODUCT_NAME = "laptop"            # Product to search
    MIN_PRICE = 30000                  # Minimum price filter
    MAX_PRICE = 50000                  # Maximum price filter
    PRODUCT_INDEX = 1                  # Which product to select (1 = first)
    
    try:
        # Step 1: Login
        print("STEP 1: Logging in to Amazon...")
        if not login_to_amazon(driver, EMAIL, PASSWORD):
            print("⚠ Login failed. Exiting...")
            return
        
        print("\nWaiting 3 seconds...\n")
        time.sleep(3)
        
        # Step 2: Search product
        print("STEP 2: Searching for product...")
        if not search_product(driver, PRODUCT_NAME):
            print("⚠ Search failed. Exiting...")
            return
        
        # Step 3: Apply price filter
        print("\nSTEP 3: Applying price filter...")
        if not filter_by_price(driver, MIN_PRICE, MAX_PRICE):
            print("⚠ Filtering failed. Continuing anyway...")
        
        # Step 4: Select product
        print("\nSTEP 4: Selecting product...")
        if not select_product(driver, PRODUCT_INDEX):
            print("⚠ Product selection failed. Exiting...")
            return
        
        # Step 5: Get product details
        print("\nSTEP 5: Extracting product details...")
        product_details = get_product_details(driver)
        
        # Step 6: Add to cart
        print("STEP 6: Adding product to cart...")
        if not add_to_cart(driver):
            print("⚠ Failed to add to cart. Exiting...")
            return
        
        # Step 7: View cart
        print("\nSTEP 7: Viewing shopping cart...")
        view_cart(driver)
        
        # Step 8: Logout
        print("\nSTEP 8: Logging out...")
        logout_from_amazon(driver)
        
        # Final success message
        print("\n" + "="*60)
        print("✓✓✓ ALL STEPS COMPLETED SUCCESSFULLY ✓✓✓")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗✗✗ MAIN EXECUTION ERROR: {e} ✗✗✗\n")
        
    finally:
        # Wait before closing
        print("Closing browser in 5 seconds...")
        time.sleep(5)
        
        # Close browser
        driver.quit()
        print("✓ Browser closed")
        print("\n" + "="*60)
        print("SCRIPT EXECUTION COMPLETED")
        print("="*60 + "\n")

# =============================================================================
# PROGRAM ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    main_ecommerce()