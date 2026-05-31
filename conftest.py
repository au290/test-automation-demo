import pytest
import logging
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# ========== LOGGING SETUP ==========
LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, "test_run.log"), mode="w", encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("AUTOTEST")


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                    help="Browser to run tests: chrome or firefox")
    parser.addoption("--base-url", action="store",
                    default="https://demo.automationtesting.in",
                    help="Base URL of the application under test")
    parser.addoption("--headless", action="store", default="false",
                    help="Run browser in headless mode: true or false")


@pytest.fixture(scope="session")
def browser_type(request):
    return request.config.getoption("--browser").lower()


@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url")


@pytest.fixture(scope="session")
def headless_mode(request):
    return request.config.getoption("--headless").lower() == "true"


@pytest.fixture(scope="function")
def driver(browser_type, headless_mode):
    logger.info(f"Creating WebDriver: browser={browser_type}, headless={headless_mode}")

    if browser_type == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-notifications")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        if headless_mode:
            options.add_argument("--headless=new")

        try:
            # Try with webdriver-manager
            try:
                from webdriver_manager.chrome import ChromeDriverManager
                service = ChromeService(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=options)
                logger.info("ChromeDriver started via webdriver-manager")
            except Exception as e:
                logger.warning(f"webdriver-manager failed: {e}, trying direct chromedriver")
                driver = webdriver.Chrome(options=options)
                logger.info("ChromeDriver started directly")
        except Exception as e:
            logger.error(f"Failed to start ChromeDriver: {e}")
            raise

    elif browser_type == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        if headless_mode:
            options.add_argument("--headless")

        try:
            from webdriver_manager.firefox import GeckoDriverManager
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)
            logger.info("GeckoDriver started via webdriver-manager")
        except Exception as e:
            logger.warning(f"webdriver-manager failed: {e}, trying direct geckodriver")
            driver = webdriver.Firefox(options=options)
            logger.info("GeckoDriver started directly")
    else:
        raise ValueError(f"Unsupported browser: {browser_type}")

    driver.implicitly_wait(10)
    logger.info(f"WebDriver ready: {driver.capabilities.get('browserName', 'unknown')}")
    yield driver

    logger.info("Closing WebDriver")
    driver.quit()