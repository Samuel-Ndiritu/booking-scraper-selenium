from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BookingFiltration:
    """
    A helper class to apply filters on Booking.com search results.

    Provides methods to:
    - Set booking preferences (e.g., "No prepayment")
    - Sort results by price (lowest first)
    """

    def __init__(self, driver, safely_click):
        """
        Initialize the filtration helper.

        Args:
            driver: Selenium WebDriver instance
            safely_click: Wrapper function to safely click elements (handles popups/retries)
        """
        self.driver = driver
        self.safely_click = safely_click

    def set_preference(self):
        """
        Apply booking preferences such as "No prepayment".
        """
        try:
            self.safely_click((By.XPATH, "//label[.//div[contains(text(), 'No prepayment')]]"))
            print('Preference set successfully!')
            time.sleep(2)  # Wait briefly for filter to apply
        except Exception as e:
            print(f'Failed to set preference: {e}')

    def set_price_preference(self):
        """
        Sort results by price (lowest first).
        """
        wait = WebDriverWait(self.driver, 10)

        # Open the sort dropdown
        try:
            self.safely_click((By.CSS_SELECTOR, 'button[data-testid="sorters-dropdown-trigger"]'))
            print('Price preference menu opened...')
        except Exception as e:
            print(f'Error opening sort menu: {e}')

        # Select "Price (lowest first)" option
        try:
            self.safely_click((By.CSS_SELECTOR, 'button[aria-label="Price (lowest first)"]'))
            print('Price preference selected!')
        except Exception as e:
            print(f'Failed to set price preference: {e}')
