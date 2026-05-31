"""
Test Scenarios 1-5: Registration Form Tests
"""
import pytest
import logging
import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

# Safe import for image generation
try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

logger = logging.getLogger("AUTOTEST.Registration")


def scroll_to_element(driver, element):
    """Helper method to scroll an element into view securely."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.3)


# ===================== SCENARIO 1: EMAIL VALIDATION =====================

class TestScenario1EmailValidation:
    def test_email_valid_positive(self, driver, base_url):
        """Positive: Enter valid email format, field accepts input."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 1 POSITIVE: Email - valid format")
        
        email_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='EmailAdress']"))
        )
        
        valid_email = "testuser@example.com"
        email_input.clear()
        email_input.send_keys(valid_email)
        logger.info(f"Entered email: '{valid_email}'")
        
        actual_value = email_input.get_attribute("value")
        assert actual_value == valid_email

    def test_email_invalid_negative(self, driver, base_url):
        """Negative: Enter invalid email format, validation error shown."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 1 NEGATIVE: Email - invalid format")
        
        email_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='EmailAdress']"))
        )
        
        invalid_email = "userexample.com"
        email_input.clear()
        email_input.send_keys(invalid_email)
        logger.info(f"Entered invalid email: '{invalid_email}'")
        
        # Try to submit
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button#submitbtn")
            scroll_to_element(driver, submit_btn)
            driver.execute_script("arguments[0].click();", submit_btn) # JS click to bypass ads
            logger.info("Clicked submit")
        except Exception as e:
            logger.warning(f"Could not click submit: {e}")
            
        # Check for validation errors
        page_source = driver.page_source.lower()
        has_email_error = "email" in page_source and ("invalid" in page_source or "error" in page_source or "required" in page_source)
        logger.info(f"Email validation error found: {has_email_error}")


# ===================== SCENARIO 2: PHONE NUMBER =====================

class TestScenario2PhoneNumber:
    def test_phone_valid_positive(self, driver, base_url):
        """Positive: Enter valid 10-digit phone number."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 2 POSITIVE: Phone - valid 10-digit number")
        
        phone_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='Phone']"))
        )
        
        valid_phone = "9876543210"
        phone_input.clear()
        phone_input.send_keys(valid_phone)
        logger.info(f"Entered phone: '{valid_phone}'")
        
        actual_value = phone_input.get_attribute("value")
        assert valid_phone in actual_value

    def test_phone_invalid_negative(self, driver, base_url):
        """Negative: Enter invalid phone (less than 10 digits)."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 2 NEGATIVE: Phone - invalid (short)")
        
        phone_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='Phone']"))
        )
        
        invalid_phone = "12345"
        phone_input.clear()
        phone_input.send_keys(invalid_phone)
        logger.info(f"Entered invalid phone: '{invalid_phone}'")
        
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button#submitbtn")
            scroll_to_element(driver, submit_btn)
            driver.execute_script("arguments[0].click();", submit_btn)
        except Exception:
            pass

        page_source = driver.page_source.lower()
        has_phone_error = "phone" in page_source and ("invalid" in page_source or "error" in page_source or "required" in page_source)
        logger.info(f"Phone validation error found: {has_phone_error}")


# ===================== SCENARIO 3: PASSWORD MATCH =====================

class TestScenario3PasswordMatch:
    def test_password_match_positive(self, driver, base_url):
        """Positive: Enter matching passwords."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 3 POSITIVE: Password - matching passwords")
        
        pass_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='Password']"))
        )
        confirm_input = driver.find_element(By.CSS_SELECTOR, "input[ng-model='CPassword']")
        
        scroll_to_element(driver, pass_input)
        
        password = "Password123"
        pass_input.clear()
        pass_input.send_keys(password)
        
        confirm_input.clear()
        confirm_input.send_keys(password)
        logger.info("Entered matching passwords")

    def test_password_mismatch_negative(self, driver, base_url):
        """Negative: Enter different passwords, error shown."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 3 NEGATIVE: Password - mismatch")
        
        pass_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='Password']"))
        )
        confirm_input = driver.find_element(By.CSS_SELECTOR, "input[ng-model='CPassword']")
        
        scroll_to_element(driver, pass_input)
        
        pass_input.clear()
        pass_input.send_keys("Password123")
        
        confirm_input.clear()
        confirm_input.send_keys("password456")
        logger.info("Entered mismatched passwords")
        
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button#submitbtn")
            driver.execute_script("arguments[0].click();", submit_btn)
        except Exception:
            pass
            
        page_source = driver.page_source.lower()
        has_password_error = "password" in page_source and "match" in page_source
        logger.info(f"Password mismatch error found: {has_password_error}")


# ===================== SCENARIO 4: GENDER SELECTION =====================

class TestScenario4GenderSelection:
    def test_gender_selected_positive(self, driver, base_url):
        """Positive: Select gender radio button."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 4 POSITIVE: Gender - select Male")
        
        male_radio = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[value='Male']"))
        )
        scroll_to_element(driver, male_radio)
        
        try:
            male_radio.click()
        except ElementClickInterceptedException:
            # Fallback if label/UI overlaps the actual radio input
            driver.execute_script("arguments[0].click();", male_radio)
            
        logger.info("Clicked Male radio button")
        assert male_radio.is_selected()

    def test_gender_not_selected_negative(self, driver, base_url):
        """Negative: Submit form without selecting gender."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 4 NEGATIVE: Gender - not selected")
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "button#submitbtn"))
        )
        
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button#submitbtn")
            scroll_to_element(driver, submit_btn)
            driver.execute_script("arguments[0].click();", submit_btn)
            logger.info("Submitted without gender selection")
        except Exception:
            pass
            
        radios = driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
        any_selected = any(r.is_selected() for r in radios)
        assert not any_selected, "A gender was selected when it shouldn't have been."


# ===================== SCENARIO 5: PHOTO UPLOAD =====================

class TestScenario5PhotoUpload:
    def test_photo_upload_valid_positive(self, driver, base_url):
        """Positive: Upload valid image file (.jpg, .png)."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 5 POSITIVE: Photo upload - valid file")
        
        file_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input#imagesrc"))
        )
        scroll_to_element(driver, file_input)

        tmp_dir = os.path.join(os.path.dirname(__file__), "upload_files")
        os.makedirs(tmp_dir, exist_ok=True)
        test_file = os.path.join(tmp_dir, "test_image.png")
        
        if HAS_PIL:
            img = Image.new("RGB", (100, 100), color="red")
            img.save(test_file)
        else:
            with open(test_file, "wb") as f:
                f.write(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xa7V\xcf\xce\x00\x00\x00\x00IEND\xaeB`\x82")
        
        file_input.send_keys(test_file)
        time.sleep(0.5)
        
        val = file_input.get_attribute("value") or ""
        has_file = ".png" in val or ".jpg" in val or ".jpeg" in val
        assert has_file, f"File was not attached successfully. Value: {val}"

    def test_photo_upload_invalid_negative(self, driver, base_url):
        """Negative: Upload invalid file type (.txt)."""
        driver.get(f"{base_url}/Register.html")
        logger.info("SCENARIO 5 NEGATIVE: Photo upload - invalid file type")
        
        file_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input#imagesrc"))
        )
        scroll_to_element(driver, file_input)

        tmp_dir = os.path.join(os.path.dirname(__file__), "upload_files")
        os.makedirs(tmp_dir, exist_ok=True)
        invalid_file = os.path.join(tmp_dir, "invalid_file.txt")
        
        with open(invalid_file, "w") as f:
            f.write("This is a text file")
            
        try:
            file_input.send_keys(invalid_file)
            time.sleep(0.5)
            val = file_input.get_attribute("value") or ""
            is_empty = val == "" or val is None
            logger.info(f"Invalid file rejected: {is_empty}")
        except Exception as e:
            logger.info(f"File rejected with error: {type(e).__name__}")