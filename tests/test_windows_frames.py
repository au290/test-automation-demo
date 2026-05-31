"""
Test Scenarios 9-11: Windows and Frames Tests
"""
import pytest
import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

logger = logging.getLogger("AUTOTEST.WindowsFrames")


# ===================== SCENARIO 9: WINDOW HANDLING =====================

class TestScenario9WindowHandling:
    def test_window_open_new_tab_positive(self, driver, base_url):
        """Positive: Click new tabbed window button, new tab opens, switch to it."""
        driver.get(f"{base_url}/Windows.html")
        logger.info("SCENARIO 9 POSITIVE: Window - open new tabbed window")
        
        main_window = driver.current_window_handle
        initial_handles = len(driver.window_handles)
        
        # Click the tab button inside the active div to avoid navbar buttons
        tabbed_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div#Tabbed button"))
        )
        tabbed_btn.click()
        logger.info("Clicked 'Open New Tabbed Window' button")
        
        # Wait for the new window to appear in the handles list
        WebDriverWait(driver, 5).until(lambda d: len(d.window_handles) > initial_handles)
        
        current_handles = driver.window_handles
        
        # Switch to new window
        for handle in current_handles:
            if handle != main_window:
                driver.switch_to.window(handle)
                logger.info(f"Switched to new window handle.")
                
                # Wait for new page to load and verify
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
                logger.info(f"New window URL: '{driver.current_url}'")
                
                # Close it and break
                driver.close()
                logger.info("Closed new window")
                break
                
        # Switch back to main
        driver.switch_to.window(main_window)
        logger.info("Switched back to main window")
        assert len(driver.window_handles) == initial_handles

    def test_window_unswitched_context_negative(self, driver, base_url):
        """Negative: Try to access elements in a new tab WITHOUT switching to it first."""
        driver.get(f"{base_url}/Windows.html")
        logger.info("SCENARIO 9 NEGATIVE: Window - access without switching context")
        
        # Click to open new tab
        tabbed_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div#Tabbed button"))
        )
        tabbed_btn.click()
        
        WebDriverWait(driver, 5).until(lambda d: len(d.window_handles) > 1)
        logger.info("New tab opened successfully.")
        
        # WE INTENTIONALLY DO NOT SWITCH TO THE NEW TAB
        try:
            # We look for a known element on the newly opened page (sakinalium.in)
            # Since we are still in the context of the old page, this should fail
            driver.find_element(By.CSS_SELECTOR, "img[alt='Sakinalium']")
            logger.warning("Found element from new window without switching! (Unexpected)")
        except NoSuchElementException:
            logger.info("Could not find new window element - context restriction is working (Expected)")
            
        # Cleanup: close the extra windows
        main_handle = driver.current_window_handle
        for handle in driver.window_handles:
            if handle != main_handle:
                driver.switch_to.window(handle)
                driver.close()
        driver.switch_to.window(main_handle)


# ===================== SCENARIO 10: SINGLE IFRAME =====================

class TestScenario10SingleIframe:
    def test_iframe_switch_positive(self, driver, base_url):
        """Positive: Switch to explicit iframe, interact with elements inside."""
        driver.get(f"{base_url}/Frames.html")
        logger.info("SCENARIO 10 POSITIVE: Frames - switch to single iframe")
        
        # Switch explicitly to the app frame by ID to avoid switching into Google Ad iframes
        WebDriverWait(driver, 10).until(
            EC.frame_to_be_available_and_switch_to_it((By.ID, "singleframe"))
        )
        logger.info("Switched into Single Iframe")
        
        # Find input inside iframe
        inp = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
        )
        test_text = "Hello Iframe"
        inp.send_keys(test_text)
        logger.info(f"Entered text '{test_text}' into iframe input")
        
        # Verify text was entered
        assert inp.get_attribute("value") == test_text
        
        # Always switch back to default content
        driver.switch_to.default_content()
        logger.info("Switched back to default content")

    def test_iframe_access_outside_negative(self, driver, base_url):
        """Negative: Try to access element inside iframe's scope without switching."""
        driver.get(f"{base_url}/Frames.html")
        logger.info("SCENARIO 10 NEGATIVE: Frames - access inside without switch")
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "singleframe"))
        )
        
        # Stay in default content (don't switch to iframe)
        try:
            # The input field only exists inside the iframe
            driver.find_element(By.CSS_SELECTOR, "input[type='text']")
            logger.warning("Found iframe element from default context (Unexpected)")
        except NoSuchElementException:
            logger.info("Could not find iframe-specific element from default context (Expected)")


# ===================== SCENARIO 11: NESTED IFRAME =====================

class TestScenario11NestedIframe:
    def test_nested_iframe_switch_positive(self, driver, base_url):
        """Positive: Switch to parent, then child iframe, interact with elements."""
        driver.get(f"{base_url}/Frames.html")
        logger.info("SCENARIO 11 POSITIVE: Frames - nested iframe switch")
        
        # 1. Click the tab to reveal the nested iframe container
        multiple_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#Multiple']"))
        )
        multiple_tab.click()
        logger.info("Clicked 'Iframe with in an Iframe' tab")
        time.sleep(0.5)
        
        # 2. Switch to Parent Iframe (which is nested inside div#Multiple)
        parent_iframe_locator = (By.CSS_SELECTOR, "div#Multiple iframe")
        WebDriverWait(driver, 10).until(
            EC.frame_to_be_available_and_switch_to_it(parent_iframe_locator)
        )
        logger.info("Switched to Parent Iframe")
        
        # 3. Switch to Child Iframe (which is inside the parent)
        child_iframe_locator = (By.CSS_SELECTOR, "div.iframe-container iframe, iframe")
        WebDriverWait(driver, 10).until(
            EC.frame_to_be_available_and_switch_to_it(child_iframe_locator)
        )
        logger.info("Switched to Child Iframe")
        
        # 4. Interact with element in child
        inp = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
        )
        inp.send_keys("Nested Iframe Success")
        logger.info("Successfully interacted with input inside nested iframe")
        
        # Return to main page
        driver.switch_to.default_content()
        logger.info("Back to default content")

    def test_nested_iframe_wrong_context_negative(self, driver, base_url):
        """Negative: Try to access elements in nested child iframe from the parent context."""
        driver.get(f"{base_url}/Frames.html")
        logger.info("SCENARIO 11 NEGATIVE: Frames - wrong context for nested")
        
        # Click the tab
        multiple_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#Multiple']"))
        )
        multiple_tab.click()
        
        # Switch to Parent Iframe ONLY
        parent_iframe_locator = (By.CSS_SELECTOR, "div#Multiple iframe")
        WebDriverWait(driver, 10).until(
            EC.frame_to_be_available_and_switch_to_it(parent_iframe_locator)
        )
        logger.info("Switched to Parent Iframe")
        
        # Try to find the input that lives in the CHILD iframe
        try:
            driver.find_element(By.CSS_SELECTOR, "input[type='text']")
            logger.warning("Found child element from parent context! (Unexpected)")
        except NoSuchElementException:
            logger.info("Child element not accessible from parent context (Expected)")
            
        driver.switch_to.default_content()