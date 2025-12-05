# [file name]: Add item to shopping cart.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

print('🚀 TEST: Add item to shopping cart')
print('=' * 50)

driver = webdriver.Firefox()
wait = WebDriverWait(driver, 10)

try:
    driver.get('https://automationexercise.com/products')
    print('✅ Products page loaded')
    time.sleep(2)

    print('\n📦 Step 1: Looking for products...')

    # Try different selectors for products
    product_selectors = [
        "div.product-image-wrapper",  # Common wrapper
        "div.features-items div.col-sm-4",  # Grid item
        "div.single-products",  # Single product
        "div.productinfo.text-center"  # Product info
    ]

    products = None
    for selector in product_selectors:
        try:
            products = driver.find_elements(By.CSS_SELECTOR, selector)
            if products:
                print(f'✅ Found {len(products)} products using: {selector}')
                break
        except:
            continue

    if not products:
        print('❌ No products found with any selector')
        print('Trying alternative approach...')

        # Try to find product links directly
        product_links = driver.find_elements(
            By.XPATH, "//a[contains(@href, '/product_details/')]")
        if product_links:
            print(f'✅ Found {len(product_links)} product links')
            product_links[0].click()
        else:
            raise Exception("Could not find any products or product links")
    else:
        # Click on first product
        print('\n👆 Clicking on first product...')

        # Try different click methods
        click_success = False
        for product in products[:3]:  # Try first 3 products
            try:
                # Try to find a clickable element within the product
                clickable = product.find_element(By.TAG_NAME, "a")
                clickable.click()
                click_success = True
                print('✅ Clicked on product')
                break
            except:
                continue

        if not click_success:
            # Direct approach - click product image or view product
            view_product_buttons = driver.find_elements(
                By.XPATH, "//a[text()='View Product' or contains(text(), 'View')]")
            if view_product_buttons:
                view_product_buttons[0].click()
                print('✅ Clicked "View Product" button')
            else:
                print('❌ Could not click on product')
                raise Exception("Could not navigate to product details")

    time.sleep(3)

    print('\n🔍 Step 2: On product details page...')
    print(f'Current URL: {driver.current_url}')

    if 'product_details' not in driver.current_url:
        print('⚠️ Not on product details page, trying direct navigation...')
        # Try to go to a known product
        driver.get('https://automationexercise.com/product_details/1')
        time.sleep(3)

    print('\n🛒 Step 3: Adding to cart...')

    # Try different selectors for add to cart button
    add_to_cart_selectors = [
        "button.btn.btn-default.cart",
        "button[type='button']",
        "//button[contains(text(), 'Add to cart')]",
        "input[value='Add to cart']",
        "a.add-to-cart",
        "button.add-to-cart"
    ]

    added = False
    for selector in add_to_cart_selectors:
        try:
            if selector.startswith('//'):
                button = driver.find_element(By.XPATH, selector)
            else:
                button = driver.find_element(By.CSS_SELECTOR, selector)

            if button.is_displayed() and button.is_enabled():
                print(f'✅ Found add to cart button with: {selector}')
                button.click()
                print('✅ Clicked add to cart button')
                added = True
                time.sleep(2)
                break
        except:
            continue

    if not added:
        print('❌ Could not find add to cart button')
        print('Trying JavaScript click...')

        # Try JavaScript click on possible buttons
        try:
            driver.execute_script("""
                var buttons = document.querySelectorAll('button, input[type="button"], a');
                for(var i = 0; i < buttons.length; i++) {
                    var btnText = buttons[i].innerText || buttons[i].value || '';
                    if(btnText.toLowerCase().includes('add to cart')) {
                        buttons[i].click();
                        return true;
                    }
                }
                return false;
            """)
            added = True
            time.sleep(2)
        except:
            pass

    print('\n👀 Step 4: Checking for confirmation...')
    time.sleep(2)

    # Check for modal or confirmation
    modal_found = False
    try:
        # Wait for modal
        modal = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".modal-content, .modal-dialog, [class*='modal']"))
        )
        print('✅ Modal/popup appeared')
        modal_found = True

        # Try to click "View Cart" in modal
        try:
            view_cart_btn = modal.find_element(
                By.XPATH, ".//a[contains(text(), 'View Cart') or contains(text(), 'cart')]")
            view_cart_btn.click()
            print('✅ Clicked "View Cart" in modal')
        except:
            # If no view cart button, close modal and navigate to cart
            try:
                close_btn = modal.find_element(
                    By.CSS_SELECTOR, ".close, button[data-dismiss='modal']")
                close_btn.click()
                print('✅ Closed modal')
            except:
                pass

            # Navigate to cart
            driver.get('https://automationexercise.com/view_cart')

    except TimeoutException:
        print('⚠️ No modal appeared, checking page for success message...')

        # Check page for success indicators
        page_text = driver.page_source.lower()
        if 'added' in page_text or 'success' in page_text or 'cart' in page_text:
            print('✅ Item likely added (found success keywords)')

        # Navigate to cart to verify
        driver.get('https://automationexercise.com/view_cart')

    time.sleep(3)

    print('\n✅ Step 5: Verifying cart contents...')
    print(f'Cart URL: {driver.current_url}')

    # Check cart page
    cart_indicators = [
        ("cart items",
         "tr.cart_product, tr[id*='product'], .cart_description"),
        ("cart table", "table.cart_table, #cart_info_table, table.shop_table"),
        ("cart total", "td.cart_total, .cart_total_price, .total")
    ]

    cart_verified = False
    for name, selector in cart_indicators:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            if elements:
                print(f'✅ {name}: Found {len(elements)} element(s)')
                cart_verified = True
        except:
            continue

    # Check for empty cart message
    page_text = driver.page_source.lower()
    if 'empty' in page_text or 'no item' in page_text or 'cart is empty' in page_text:
        print('❌ Cart appears to be empty')
        cart_verified = False

    if cart_verified:
        print('\n🎉 TEST PASSED: Item successfully added to cart!')
    else:
        print('\n❌ TEST FAILED: Could not verify item in cart')
        print('Debug info:')
        print(f'Page title: {driver.title}')
        print(f'Page contains "cart": {"cart" in page_text}')
        print(f'Page contains "empty": {"empty" in page_text}')

finally:
    print('\n' + '=' * 50)
    print('🔚 Test completed')
    driver.quit()
