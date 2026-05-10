import os
import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys

# Configuration
LOGIN_URL = "https://oshcity.businesshouse.uz/login/"
BASE_URL = "https://oshcity.businesshouse.uz/house/show-more-oshcity/%D0%9B%D0%BE%D1%82%2030"
OUTPUT_FILE = "apartments_data.json"
PROGRESS_FILE = "progress.txt"  # File to track progress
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

def load_existing_data():
    """Load existing data from JSON file if it exists"""
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def load_progress():
    """Load progress tracking if exists"""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r') as f:
            return int(f.read().strip())
    return 0

def save_progress(index):
    """Save current progress position"""
    with open(PROGRESS_FILE, 'w') as f:
        f.write(str(index))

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

def extract_apartment_details(driver, detail_url):
    """Extract apartment details from the detail page"""
    debug_print(f"Extracting details from: {detail_url}")
    
    try:
        # Open detail page in new tab
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        driver.get(detail_url)
        
        # Wait for table to load
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".table.table-bordered")))
        
        # Extract table data
        table = driver.find_element(By.CSS_SELECTOR, ".table.table-bordered")
        rows = table.find_elements(By.TAG_NAME, "tr")
        
        details = {}
        for row in rows:
            try:
                cells = row.find_elements(By.TAG_NAME, "td")
                if len(cells) == 2:
                    key = cells[0].text.strip()
                    value = cells[1].text.strip()
                    details[key] = value
            except:
                continue
        
        debug_print(f"Extracted details: {details}")
        
        # Close the detail tab and return to main window
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        
        return details
        
    except Exception as e:
        debug_print(f"Error extracting details: {e}")
        driver.save_screenshot("details_error.png")
        if len(driver.window_handles) > 1:
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        return None

def process_apartment(driver, link):
    """Process each apartment to get its details"""
    apartment_number = link.text.strip()
    debug_print(f"\nProcessing apartment {apartment_number}")
    
    try:
        # Click the apartment link
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", link)
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", link)
        debug_print(f"Clicked link for apartment {apartment_number}")
        
        # Wait for modal to appear
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.visibility_of_element_located((By.ID, "exampleModal")))
        debug_print("Modal appeared")
        
        # Find and click the details button
        detail_button = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.modalPodrobnoButton")))
        
        detail_url = detail_button.get_attribute("href")
        debug_print(f"Found detail URL: {detail_url}")
        
        # Extract details from detail page
        details = extract_apartment_details(driver, detail_url)
        
        # Close the modal
        try:
            close_btn = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#exampleModal button[data-bs-dismiss='modal']")))
            driver.execute_script("arguments[0].click();", close_btn)
        except:
            body = driver.find_element(By.TAG_NAME, 'body')
            body.send_keys(Keys.ESCAPE)
        
        debug_print("Modal closed")
        time.sleep(1)
        
        return {
            "apartment_number": apartment_number,
            "details": details if details else {}
        }
        
    except Exception as e:
        debug_print(f"Error processing apartment {apartment_number}: {str(e)}")
        driver.save_screenshot(f"error_apt_{apartment_number}.png")
        return None

def main():
    # Load existing data and progress
    apartments_data = load_existing_data()
    processed_apartments = {apt['apartment_number'] for apt in apartments_data}
    start_index = load_progress()
    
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
        
        # Process each link starting from where we left off
        success_count = len(apartments_data)
        for i in range(start_index, len(links)):
            link = links[i]
            apartment_number = link.text.strip()
            
            # Skip already processed apartments
            if apartment_number in processed_apartments:
                debug_print(f"\nSkipping already processed apartment {apartment_number}")
                continue
                
            debug_print(f"\nProcessing link {i+1}/{len(links)}")
            result = process_apartment(driver, link)
            if result:
                apartments_data.append(result)
                success_count += 1
                processed_apartments.add(apartment_number)
            
            # Save progress periodically
            if (i+1) % 5 == 0 or (i+1) == len(links):
                with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
                    json.dump(apartments_data, f, ensure_ascii=False, indent=2)
                save_progress(i+1)
                debug_print(f"Saved progress after {i+1} apartments")
        
        print("\nOperation completed!")
        print(f"Successfully extracted {success_count}/{len(links)} apartment details")
        print(f"Data saved to: {OUTPUT_FILE}")
        
    except Exception as e:
        debug_print(f"Fatal error: {e}")
        if 'driver' in locals():
            driver.save_screenshot("fatal_error.png")
    finally:
        # Save whatever data we collected
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(apartments_data, f, ensure_ascii=False, indent=2)
        
        if 'driver' in locals():
            input("Press Enter to close browser...")
            driver.quit()

if __name__ == "__main__":
    main()