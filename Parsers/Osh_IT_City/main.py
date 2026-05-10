import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from urllib.parse import unquote

# Configuration
LOGIN_URL = "https://oshcity.businesshouse.uz/login/"
BASE_URL = "https://oshcity.businesshouse.uz/house/show-more-oshcity/%D0%9B%D0%BE%D1%82%2031"
DOWNLOAD_DIR = "oshcity_popup_images"
WAIT_TIMEOUT = 25
DEBUG = True

def debug_print(message):
    if DEBUG:
        print(f"[DEBUG] {message}")

def setup_driver():
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_experimental_option("detach", True)
    return chrome_options

def manual_login(driver):
    print("\nMANUAL LOGIN REQUIRED:")
    print(f"1. Browser will open to: {LOGIN_URL}")
    print("2. Enter your credentials and complete login")
    print("3. Press Enter here when you're logged in")
    
    driver.get(LOGIN_URL)
    input("Press Enter after successful login...")

def find_apartment_links(driver):
    """Find all apartment links based on the known HTML structure"""
    debug_print("\nSearching for apartment links...")
    
    selector = "a.open_modal_flat.flat_block.btn_flats.bg-success"
    
    try:
        links = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, selector)))
        debug_print(f"Found {len(links)} apartment links")
        
        valid_links = []
        for link in links:
            text = link.text.strip()
            if text.isdigit():
                valid_links.append(link)
                debug_print(f"Found apartment link: {text}")
        
        return valid_links
        
    except Exception as e:
        debug_print(f"Error finding apartment links: {e}")
        driver.save_screenshot("links_error.png")
        return []

def download_image(url, filepath, cookies=None):
    """Download an image from a URL and save it to filepath"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, cookies=cookies, stream=True, timeout=30)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            return True
        return False
    except Exception as e:
        debug_print(f"Error downloading image: {e}")
        return False

def capture_popup_content(driver, link):
    """Download the actual image from the popup"""
    apartment_number = link.text.strip()
    debug_print(f"\nProcessing apartment {apartment_number}")
    
    try:
        # Click the link using JavaScript
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", link)
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", link)
        debug_print(f"Clicked link for apartment {apartment_number}")
        
        # Wait for modal to appear
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.visibility_of_element_located((By.ID, "exampleModal")))
        debug_print("Modal appeared")
        
        # Wait for image to load
        time.sleep(2)
        
        # Get the image element and its URL
        img_element = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#exampleModal .modal-body img.img-fluid")))
        
        img_url = img_element.get_attribute('src')
        debug_print(f"Found image URL: {img_url}")
        
        # Create directory if not exists
        os.makedirs(DOWNLOAD_DIR, exist_ok=True)
        
        # Clean filename - handle URL encoded characters and spaces
        clean_url = unquote(img_url).replace(' ', '_')
        file_ext = clean_url.split('.')[-1].split('?')[0]
        filename = f"Lot31_Apt{apartment_number}.{file_ext}"
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        
        # Get cookies from Selenium for authenticated download
        cookies = {c['name']: c['value'] for c in driver.get_cookies()}
        
        # Download the image
        if download_image(img_url, filepath, cookies):
            debug_print(f"Successfully saved image: {filename}")
        else:
            debug_print(f"Failed to download image for apartment {apartment_number}")
            return False
        
        # Try to close modal - use multiple methods if one fails
        try:
            # Method 1: Find close button and click
            close_btn = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#exampleModal button[data-bs-dismiss='modal'], #exampleModal .btn-close")))
            driver.execute_script("arguments[0].click();", close_btn)
        except:
            # Method 2: Press escape key if button not found
            from selenium.webdriver.common.keys import Keys
            body = driver.find_element(By.TAG_NAME, 'body')
            body.send_keys(Keys.ESCAPE)
        
        debug_print("Modal closed")
        time.sleep(1)
        return True
        
    except Exception as e:
        debug_print(f"Error processing apartment {apartment_number}: {str(e)}")
        driver.save_screenshot(f"error_apt_{apartment_number}.png")
        return False

def main():
    try:
        debug_print("Initializing ChromeDriver...")
        chrome_options = setup_driver()
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
        
        # Manual login
        manual_login(driver)
        
        # Navigate to target page
        debug_print(f"Navigating to: {BASE_URL}")
        driver.get(BASE_URL)
        time.sleep(5)  # Wait for initial load
        
        # Find apartment links
        links = find_apartment_links(driver)
        
        if not links:
            debug_print("No apartment links found")
            print("\nFailed to find apartment links. Please check:")
            print("1. Verify you're on the correct page after login")
            print("2. Check the saved screenshots for reference")
            return
        
        debug_print(f"\nFound {len(links)} apartment links to process")
        
        # Process each link
        success_count = 0
        for i, link in enumerate(links, 1):
            debug_print(f"\nProcessing link {i}/{len(links)}")
            for attempt in range(3):  # Try up to 3 times
                if capture_popup_content(driver, link):
                    success_count += 1
                    break
                debug_print(f"Retry {attempt + 1} for link {i}")
                time.sleep(3)
        
        print("\nOperation completed!")
        print(f"Successfully downloaded {success_count}/{len(links)} images")
        print(f"Check the '{DOWNLOAD_DIR}' folder for results")
        
    except Exception as e:
        debug_print(f"Fatal error: {e}")
        if 'driver' in locals():
            driver.save_screenshot("fatal_error.png")
    finally:
        if 'driver' in locals():
            input("Press Enter to close browser...")
            driver.quit()

if __name__ == "__main__":
    main()