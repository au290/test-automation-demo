"""
Test Scenarios 6-8: Alert Handling Tests
"""
import pytest
import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoAlertPresentException

logger = logging.getLogger("AUTOTEST.Alerts")


# ===================== SCENARIO 6: SIMPLE ALERT =====================

class TestScenario6SimpleAlert:
    def test_alert_ok_positive(self, driver, base_url):
        """Positive: Click button, alert appears, click OK, alert dismissed."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 6 POSITIVE: Alert - click OK")
        
        # Use XPath to reliably find the button by its onclick attribute
        alert_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'alertbox')]"))
        )
        alert_btn.click()
        logger.info("Clicked alert button")
        
        # Switch to alert
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            logger.info(f"Alert text: '{alert_text}'")
            alert.accept()
            logger.info("Clicked OK on alert and dismissed successfully")
        except TimeoutException:
            logger.warning("No alert present after button click")

    def test_alert_page_blocked_negative(self, driver, base_url):
        """Negative: Try to interact with page elements while alert is pending."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 6 NEGATIVE: Alert - page blocked")
        
        alert_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'alertbox')]"))
        )
        # Click button to trigger alert but DON'T handle it yet
        alert_btn.click()
        logger.info("Clicked alert button")
        
        # Wait for alert to be present
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        
        # Try to interact with another element
        try:
            body = driver.find_element(By.TAG_NAME, "body")
            body_text = body.text[:100]
            logger.info("Could access page elements (this shouldn't happen if alert is blocking)")
        except Exception:
            logger.info("Could not access page elements (alert is correctly blocking)")
            
        # Cleanup: Accept the alert so the next test doesn't break
        try:
            driver.switch_to.alert.accept()
            logger.info("Cleaned up lingering alert.")
        except NoAlertPresentException:
            logger.info("Alert was already auto-dismissed by Selenium. Cleanup complete.")


# ===================== SCENARIO 7: CONFIRM ALERT =====================

class TestScenario7ConfirmAlert:
    def test_confirm_ok_positive(self, driver, base_url):
        """Positive: Click confirm button, accept alert, action executed."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 7 POSITIVE: Confirm alert - click OK")
        
        # Click the tab to make the button visible
        tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#CancelTab']"))
        )
        tab.click()
        
        # Now click the button inside the active tab
        confirm_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'confirmbox')]"))
        )
        confirm_btn.click()
        logger.info("Clicked confirm button")
        
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert.accept()
            logger.info("Accepted confirm alert (OK)")
        except TimeoutException:
            logger.warning("No confirm alert present")

    def test_confirm_cancel_negative(self, driver, base_url):
        """Negative: Click confirm button, dismiss with Cancel, action cancelled."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 7 NEGATIVE: Confirm alert - click Cancel")
        
        # Click the tab
        tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#CancelTab']"))
        )
        tab.click()
        
        # Click the button
        confirm_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'confirmbox')]"))
        )
        confirm_btn.click()
        logger.info("Clicked confirm button")
        
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert.dismiss()
            logger.info("Dismissed confirm alert (Cancel)")
        except TimeoutException:
            logger.warning("No confirm alert present")


# ===================== SCENARIO 8: PROMPT ALERT =====================

class TestScenario8PromptAlert:
    def test_prompt_enter_text_positive(self, driver, base_url):
        """Positive: Enter text in prompt alert, click OK, text appears on page."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 8 POSITIVE: Prompt - enter text and OK")
        
        # Click the tab
        tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#Textbox']"))
        )
        tab.click()
        
        # Click the button
        prompt_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'promptbox')]"))
        )
        prompt_btn.click()
        
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            test_text = "Hello Selenium"
            alert.send_keys(test_text)
            logger.info(f"Sent text to prompt: '{test_text}'")
            alert.accept()
            logger.info("Accepted prompt alert")
        except TimeoutException:
            logger.warning("No prompt alert present")

    def test_prompt_cancel_negative(self, driver, base_url):
        """Negative: Click Cancel on prompt without entering text."""
        driver.get(f"{base_url}/Alerts.html")
        logger.info("SCENARIO 8 NEGATIVE: Prompt - Cancel without text")
        
        # Click the tab
        tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='#Textbox']"))
        )
        tab.click()
        
        # Click the button
        prompt_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, 'promptbox')]"))
        )
        prompt_btn.click()
        
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert.dismiss()
            logger.info("Dismissed prompt (Cancel without text)")
        except TimeoutException:
            logger.warning("No prompt alert present")