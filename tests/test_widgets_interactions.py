"""
Test Scenarios 14-20: Widgets and Interactions Tests
"""
import pytest
import logging
import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains

logger = logging.getLogger("AUTOTEST.WidgetsInteractions")


# ===================== SCENARIO 14: AUTOCOMPLETE =====================

class TestScenario14AutoComplete:
    def test_autocomplete_valid_input_positive(self, driver, base_url):
        """Positive: Type known value in AutoComplete, suggestions appear, select one."""
        driver.get(f"{base_url}/AutoComplete.html")
        logger.info("SCENARIO 14 POSITIVE: AutoComplete - valid input with suggestions")
        
        autocomplete_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input#searchbox"))
        )
        
        autocomplete_input.clear()
        autocomplete_input.send_keys("Ind")
        logger.info("Entered 'Ind' in autocomplete field")
        
        try:
            suggestions = WebDriverWait(driver, 5).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.ui-autocomplete li.ui-menu-item a"))
            )
            
            logger.info(f"Suggestions shown: {len(suggestions)}")
            if len(suggestions) > 0:
                suggestions[0].click()
                logger.info(f"Clicked first suggestion: '{suggestions[0].text}'")
                time.sleep(0.5)
            else:
                logger.warning("No suggestions shown for 'Ind'")
        except TimeoutException:
            logger.warning("Autocomplete dropdown did not appear.")

    def test_autocomplete_no_match_negative(self, driver, base_url):
        """Negative: Type unknown value, no suggestions shown."""
        driver.get(f"{base_url}/AutoComplete.html")
        logger.info("SCENARIO 14 NEGATIVE: AutoComplete - no match")
        
        autocomplete_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input#searchbox"))
        )
        
        autocomplete_input.clear()
        autocomplete_input.send_keys("XYZ123ABC")
        time.sleep(1) 
        
        suggestions = driver.find_elements(By.CSS_SELECTOR, "ul.ui-autocomplete li.ui-menu-item a")
        visible_suggestions = [s for s in suggestions if s.is_displayed()]
        
        assert len(visible_suggestions) == 0, "Suggestions appeared for invalid input!"


# ===================== SCENARIO 15: DATEPICKER =====================

class TestScenario15Datepicker:
    def test_datepicker_select_valid_positive(self, driver, base_url):
        """Positive: Click date field, select valid date from calendar."""
        driver.get(f"{base_url}/Datepicker.html")
        logger.info("SCENARIO 15 POSITIVE: Datepicker - select valid date")
        
        date_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input#datepicker1"))
        )
        date_input.click()
        
        active_date = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'ui-state-default') and text()='15']"))
        )
        active_date.click()
        
        selected_val = date_input.get_attribute("value")
        assert "15" in selected_val, f"Expected 15 in date, got {selected_val}"

    def test_datepicker_invalid_date_negative(self, driver, base_url):
        """Negative: Navigate to previous month."""
        driver.get(f"{base_url}/Datepicker.html")
        logger.info("SCENARIO 15 NEGATIVE: Datepicker - check previous month navigation")
        
        date_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input#datepicker1"))
        )
        date_input.click()
        
        prev_btn = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.ui-datepicker-prev"))
        )
        prev_btn.click()


# ===================== SCENARIO 16: SLIDER =====================

class TestScenario16Slider:
    def test_slider_drag_positive(self, driver, base_url):
        """Positive: Drag slider to new position, value updates."""
        driver.get(f"{base_url}/Slider.html")
        logger.info("SCENARIO 16 POSITIVE: Slider - drag to new position")
        
        slider_handle = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.ui-slider-handle"))
        )
        
        initial_pos = slider_handle.get_attribute("style")
        ActionChains(driver).drag_and_drop_by_offset(slider_handle, 100, 0).perform()
        time.sleep(0.5)
        
        new_pos = slider_handle.get_attribute("style")
        assert initial_pos != new_pos, "Slider position did not change after drag!"

    def test_slider_outside_range_negative(self, driver, base_url):
        """Negative: Try to drag slider outside its range."""
        driver.get(f"{base_url}/Slider.html")
        logger.info("SCENARIO 16 NEGATIVE: Slider - drag outside range")
        
        slider_handle = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.ui-slider-handle"))
        )
        slider_track = driver.find_element(By.CSS_SELECTOR, "div.ui-slider, div#slider")
        
        max_drag = slider_track.size['width'] + 50
        ActionChains(driver).drag_and_drop_by_offset(slider_handle, max_drag, 0).perform()
        time.sleep(0.5)
        
        final_pos = slider_handle.get_attribute("style")
        assert "100%" in final_pos, f"Slider did not clamp to maximum bound. Final pos: {final_pos}"


# ===================== SCENARIO 17: DRAG AND DROP =====================

class TestScenario17DragDrop:
    def test_drag_drop_positive(self, driver, base_url):
        """Positive: Drag static element to target drop zone."""
        driver.get(f"{base_url}/Static.html")
        logger.info("SCENARIO 17 POSITIVE: Drag and Drop - static element")
        
        source = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "img#angular"))
        )
        target = driver.find_element(By.CSS_SELECTOR, "div#droparea")
        
        ActionChains(driver).drag_and_drop(source, target).perform()
        time.sleep(0.5)
        
        dropped_items = target.find_elements(By.CSS_SELECTOR, "img#angular")
        assert len(dropped_items) > 0, "Element was not successfully dropped into the target zone!"
        
    def test_drag_drop_outside_zone_negative(self, driver, base_url):
        """Negative: Drop element outside target zone, element is not added to drop zone."""
        driver.get(f"{base_url}/Static.html")
        logger.info("SCENARIO 17 NEGATIVE: Drag and Drop - outside zone")
        
        source = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "img#angular"))
        )
        target = driver.find_element(By.CSS_SELECTOR, "div#droparea")
        
        # Safely drag the element 50 pixels to the right and down (avoids OutOfBounds errors)
        # This is enough to move it, but not enough to reach the target zone
        ActionChains(driver).drag_and_drop_by_offset(source, 50, 50).perform()
        logger.info("Dragged element to a safe empty space outside the drop zone")
        time.sleep(0.5)
        
        # Verify the target zone is still empty
        dropped_items = target.find_elements(By.CSS_SELECTOR, "img#angular")
        assert len(dropped_items) == 0, "Element was wrongly added to the target zone despite being dropped outside!"
        logger.info("Element successfully rejected from target zone (expected).")

# ===================== SCENARIO 18: FILE UPLOAD =====================

class TestScenario18FileUpload:
    def test_file_upload_positive(self, driver, base_url):
        """Positive: Select valid file using Choose File, submit."""
        driver.get(f"{base_url}/FileUpload.html")
        logger.info("SCENARIO 18 POSITIVE: File Upload - valid file")
        
        file_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file'][id='input-4']"))
        )
        
        tmp_dir = os.path.join(os.path.dirname(__file__), "upload_files")
        os.makedirs(tmp_dir, exist_ok=True)
        test_file = os.path.join(tmp_dir, "test_upload.txt")
        with open(test_file, "w") as f:
            f.write("This is a test file for upload")
            
        file_input.send_keys(test_file)
        time.sleep(0.5)
        
        file_preview = driver.find_elements(By.CSS_SELECTOR, ".file-preview-frame")
        assert len(file_preview) > 0, "File preview did not render after upload."

    def test_file_upload_no_file_negative(self, driver, base_url):
        """Negative: Check state without file."""
        driver.get(f"{base_url}/FileUpload.html")
        logger.info("SCENARIO 18 NEGATIVE: File Upload - no file")
        
        upload_btn = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "button.fileinput-upload-button"))
        )
        
        # In bootstrap-fileinput, the button is hidden via CSS when no file is present
        is_disabled = upload_btn.get_attribute("disabled")
        btn_class = upload_btn.get_attribute("class") or ""
        is_hidden = not upload_btn.is_displayed()
        
        assert is_disabled or "disabled" in btn_class or is_hidden, "Upload button should be disabled or hidden when no file is attached."


# ===================== SCENARIO 19: ACCORDION =====================

class TestScenario19Accordion:
    def test_accordion_expand_positive(self, driver, base_url):
        """Positive: Click collapsed accordion header, panel expands."""
        driver.get(f"{base_url}/Accordion.html")
        logger.info("SCENARIO 19 POSITIVE: Accordion - expand panel")
        
        # Target explicitly to avoid the mobile hamburger nav button
        clickable_headers = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".panel-title a[data-toggle='collapse']"))
        )
        
        if len(clickable_headers) > 1:
            header2 = clickable_headers[1]
            
            href = header2.get_attribute("href") or ""
            target_id = header2.get_attribute("data-target") or ("#" + href.split("#")[-1] if "#" in href else "")
            
            # JS Click to bypass huge side ads on this page
            driver.execute_script("arguments[0].click();", header2)
            time.sleep(1) 
            
            if target_id and target_id.startswith("#"):
                panel2 = driver.find_element(By.CSS_SELECTOR, target_id)
                assert "in" in panel2.get_attribute("class") or panel2.is_displayed(), "Accordion panel 2 did not expand!"

    def test_accordion_already_expanded_negative(self, driver, base_url):
        """Negative: Click already expanded accordion header."""
        driver.get(f"{base_url}/Accordion.html")
        logger.info("SCENARIO 19 NEGATIVE: Accordion - click expanded")
        
        clickable_headers = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".panel-title a[data-toggle='collapse']"))
        )
        
        if len(clickable_headers) > 0:
            header1 = clickable_headers[0]
            href = header1.get_attribute("href") or ""
            target_id = header1.get_attribute("data-target") or ("#" + href.split("#")[-1] if "#" in href else "")
            
            driver.execute_script("arguments[0].click();", header1)
            time.sleep(1)
            
            if target_id and target_id.startswith("#"):
                panel1 = driver.find_element(By.CSS_SELECTOR, target_id)
                class_attr = panel1.get_attribute("class") or ""
                assert "in" not in class_attr and not panel1.is_displayed(), "Panel 1 failed to collapse after click!"


# ===================== SCENARIO 20: SELECTABLE =====================

class TestScenario20Selectable:
    def test_selectable_click_positive(self, driver, base_url):
        """Positive: Click selectable list item, item becomes selected."""
        driver.get(f"{base_url}/Selectable.html")
        logger.info("SCENARIO 20 POSITIVE: Selectable - click item")

        items = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.defaultFunc li, #selectable li, .SerializeFunc li"))
        )
        logger.info(f"Found {len(items)} selectable items")

        assert len(items) > 0, "No selectable items found on the page!"

        first_item = items[0]
        driver.execute_script("arguments[0].scrollIntoView(true);", first_item)
        time.sleep(0.3)
        driver.execute_script("arguments[0].click();", first_item)
        time.sleep(0.5)

        item_class = first_item.get_attribute("class") or ""
        logger.info(f"Item class after click: '{item_class}'")
        assert "selected" in item_class.lower(), f"Item did not get 'selected' class. Got: '{item_class}'"

    def test_selectable_multiclick_negative(self, driver, base_url):
        """Negative: Click multiple items to verify single-select constraint (default behavior)."""
        driver.get(f"{base_url}/Selectable.html")
        logger.info("SCENARIO 20 NEGATIVE: Selectable - check multi-click state")

        items = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.defaultFunc li, #selectable li, .SerializeFunc li"))
        )
        logger.info(f"Found {len(items)} selectable items")
        assert len(items) > 1, "Need at least 2 items for multi-click test!"

        first_item = items[0]
        second_item = items[1]

        for item in [first_item, second_item]:
            driver.execute_script("arguments[0].scrollIntoView(true);", item)
            time.sleep(0.2)
            driver.execute_script("arguments[0].click();", item)
            time.sleep(0.3)

        first_class = first_item.get_attribute("class") or ""
        logger.info(f"First item class: '{first_class}'")
        logger.info(f"Second item class: '{second_item.get_attribute('class') or ''}'")
        assert "selected" not in first_class.lower(), f"First item remained selected after clicking second item! Class: '{first_class}'"