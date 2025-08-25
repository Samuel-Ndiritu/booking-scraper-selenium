from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import booking.constants as const
from booking.booking_filtrations import BookingFiltration
from booking.get_data import GetData
class Booking:
    """
    A class to automate hotel search and booking interactions on Booking.com
    using Selenium WebDriver.

    Provides helper methods for navigation, handling popups, searching destinations,
    selecting dates, configuring guest counts, applying filters, and scraping results.
    """

    def __init__(self):
        """
        Initializes the Booking automation with Chrome WebDriver.
        - Maximizes browser window
        - Uses webdriver-manager to auto-install correct ChromeDriver
        """
        options = Options()
        options.add_argument("--start-maximized")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)

    def land_first_page(self):
        """Navigates to the Booking.com homepage."""
        self.driver.get(const.BASE_URL)

    def close_popup_if_present(self):
        """Attempts to close any dismissable popup if it appears (non-blocking)."""
        try:
            close_btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label*="Dismiss"]'))
            )
            close_btn.click()
            print("Popup closed.")
        except:
            pass

    def safely_click(self, by_locator, timeout=10):
        """
        Attempts to click an element, handling popups and retrying up to 3 times.
        """
        for attempt in range(3):
            try:
                self.close_popup_if_present()
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(by_locator)
                )
                element.click()
                return
            except Exception as e:
                print(f"[Attempt {attempt+1}] Click failed: {e}")
                time.sleep(1)

    def safely_type(self, by_locator, text, timeout=10):
        """
        Attempts to type into a field, handling popups and retrying up to 3 times.
        """
        for attempt in range(3):
            try:
                self.close_popup_if_present()
                field = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(by_locator)
                )
                field.clear()
                field.send_keys(text)
                return
            except Exception as e:
                print(f"[Attempt {attempt+1}] Typing failed: {e}")
                time.sleep(1)

    def change_currency(self):
        """Opens the currency menu and sets it to USD."""
        try:
            self.safely_click((By.CSS_SELECTOR, 'button[data-testid="header-currency-picker-trigger"]'))
            print("Currency menu opened.")
            self.safely_click((By.XPATH, '//span[contains(text(), "U.S. Dollar")]/ancestor::button'))
            print("Currency changed to USD.")
        except Exception as e:
            print(f"Failed to change currency: {e}")

    def find_places_to_go(self, place_go):
        """
        Searches for a destination and selects the first autocomplete suggestion.
        """
        self.safely_click((By.NAME, 'ss'))
        self.safely_type((By.NAME, 'ss'), place_go)
        time.sleep(2)

        for attempt in range(3):
            try:
                self.close_popup_if_present()
                suggestion = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, '#autocomplete-result-0'))
                )
                suggestion.click()
                print("Place selected.")
                break
            except Exception as e:
                print(f"[Attempt {attempt+1}] Autocomplete click failed: {e}")
                time.sleep(1)

    def select_dates(self, check_in, check_out):
        """Selects check-in and check-out dates by their data-date attributes."""
        self.safely_click((By.XPATH, f'//span[@data-date="{check_in}"]'))
        self.safely_click((By.XPATH, f'//span[@data-date="{check_out}"]'))

    def select_bookings(self, count):
        """Sets the number of adults for the booking search."""
        self.safely_click((By.XPATH, '//button[@data-testid="occupancy-config"]'))

        # Decrease adults to minimum (1)
        while True:
            decrease_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((
                    By.XPATH,
                    "//button[@class='de576f5064 b46cd7aad7 e26a59bb37 c295306d66 c7a901b0e7 aaf9b6e287 c857f39cb2']"
                ))
            )
            decrease_button.click()
            adult_value = self.driver.find_element(By.ID, 'group_adults').get_attribute('value')
            if int(adult_value) == 1:
                break

        # Increase to desired count
        increase_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//button[@class='de576f5064 b46cd7aad7 e26a59bb37 c295306d66 c7a901b0e7 aaf9b6e287 dc8366caa6']"
            ))
        )
        for _ in range(count - 1):
            increase_button.click()

    def click_search(self):
        """Clicks the search button to submit the form."""
        self.safely_click((By.XPATH, '//button[@type="submit"]'))

    def apply_filtrations(self, min_price=50, max_price=200):
        """Applies hotel filters like star rating and price preferences."""
        filtrations = BookingFiltration(driver=self.driver, safely_click=self.safely_click)
        filtrations.set_preference()
        filtrations.set_price_preference()

    def getting_data(self):
        """Extracts hotel results from the search page."""
        scraped_data = GetData(driver=self.driver)
        scraped_data.exctract_results(max_results=10)
