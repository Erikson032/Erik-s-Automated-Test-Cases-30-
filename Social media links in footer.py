# [file name]: Social media links in footer.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

print('🚀 TEST: Social media links in footer')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    print('\n👇 Step 1: Scrolling to footer...')

    # Scroll to footer
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    print('\n🔗 Step 2: Checking social media links...')

    # Look for social media links
    social_platforms = ['facebook', 'twitter',
                        'youtube', 'instagram', 'linkedin']

    for platform in social_platforms:
        try:
            link = driver.find_element(
                By.XPATH, f'//a[contains(@href, "{platform}") or contains(@class, "{platform}")]')
            print(f'✅ {platform.title()} link - Found')

            # Optional: Check if clickable
            if link.is_displayed() and link.is_enabled():
                print(f'   ↪️ Clickable')

        except:
            print(f'⚠️  {platform.title()} link - Not found')

    print('\n📊 Step 3: Summary...')
    print('Note: Links are checked for presence, not actually clicked to avoid opening external sites')

finally:
    driver.quit()
    print('\n🔚 Test completed')
