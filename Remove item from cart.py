# [file name]: Remove item from cart.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print('🚀 TEST: Remove item from cart')
print('=' * 50)

driver = webdriver.Firefox()
wait = WebDriverWait(driver, 10)

try:
    # First, add an item to cart
    print('\n📦 Step 1: Adding item to cart...')
    driver.get('https://automationexercise.com/products')
    time.sleep(3)

    # Add a product to cart
    try:
        # Click on first "Add to cart" button
        add_buttons = driver.find_elements(By.CSS_SELECTOR, "a.add-to-cart")
        if add_buttons:
            add_buttons[0].click()
            time.sleep(2)

            # Close modal if appears
            try:
                wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, ".close-modal"))).click()
                print('✅ Added item to cart (modal closed)')
            except:
                print('✅ Added item to cart')
        else:
            print('❌ No add to cart buttons found')
            raise Exception("Cannot proceed without item in cart")
    except:
        print('❌ Failed to add item to cart')
        raise

    print('\n🗑️ Step 2: Going to cart page...')
    driver.get('https://automationexercise.com/view_cart')
    time.sleep(3)

    print('\n🔍 Step 3: Checking cart before removal...')
    # Count items before removal
    cart_items_before = driver.find_elements(
        By.XPATH, "//tr[contains(@class, 'cart_product') or contains(@id, 'product')]")
    print(f'📊 Cart items before: {len(cart_items_before)}')

    if len(cart_items_before) == 0:
        print('❌ No items in cart, cannot test removal')
        raise Exception("Empty cart")

    print('\n❌ Step 4: Removing item from cart...')
    # Find and click delete button
    delete_selectors = [
        "a.cart_quantity_delete",
        "a[class*='delete']",
        "i.fa.fa-times",
        "//a[contains(text(), '×') or contains(text(), 'Delete')]"
    ]

    removed = False
    for selector in delete_selectors:
        try:
            if selector.startswith('//'):
                delete_btn = driver.find_element(By.XPATH, selector)
            else:
                delete_btn = driver.find_element(By.CSS_SELECTOR, selector)

            if delete_btn.is_displayed():
                print(f'✅ Found delete button with: {selector}')
                delete_btn.click()
                time.sleep(2)
                removed = True
                break
        except:
            continue

    if not removed:
        print('❌ Could not find delete button, trying JavaScript...')
        driver.execute_script("""
            var links = document.querySelectorAll('a');
            for(var i = 0; i < links.length; i++) {
                var linkText = links[i].innerText || links[i].title || '';
                if(linkText.includes('×') || linkText.includes('Delete') || 
                   links[i].className.includes('delete')) {
                    links[i].click();
                    return true;
                }
            }
            return false;
        """)
        time.sleep(2)

    print('\n🔄 Step 5: Page reloading...')
    time.sleep(2)

    # Check if page reloaded or AJAX removal
    print('\n✅ Step 6: Verifying removal...')
    time.sleep(1)

    # Check for empty cart message or count items
    page_text = driver.page_source.lower()

    if 'empty' in page_text or 'no product' in page_text:
        print('✅ Cart is empty - item removed successfully!')
    else:
        # Count items after removal
        cart_items_after = driver.find_elements(
            By.XPATH, "//tr[contains(@class, 'cart_product') or contains(@id, 'product')]")
        print(f'📊 Cart items after: {len(cart_items_after)}')

        if len(cart_items_after) < len(cart_items_before):
            print(
                f'✅ Item removed! Before: {len(cart_items_before)}, After: {len(cart_items_after)}')
        else:
            print('❌ Item count unchanged - removal may have failed')

            # Check for confirmation message
            if 'removed' in page_text or 'deleted' in page_text:
                print('✅ Found removal confirmation message')

    print('\n🎉 TEST COMPLETED!')

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
