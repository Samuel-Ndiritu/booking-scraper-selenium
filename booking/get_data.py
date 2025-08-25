from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import pandas as pd

class GetData:
    """
    A class to scrape hotel data from Booking.com search results.

    Extracts details such as hotel name, price, link, and rating,
    and saves them into an Excel file with clickable links.
    """

    def __init__(self, driver):
        """
        Initialize with a Selenium WebDriver instance.
        """
        self.driver = driver

    def exctract_results(self, max_results=10):
        """
        Extracts hotel cards from the Booking.com results page.

        Args:
            max_results (int): Maximum number of results to scrape.

        Steps:
        - Wait for property cards to load
        - Extract name, price, link, and rating for each hotel
        - Save data into Excel with clickable links
        """
        wait = WebDriverWait(self.driver, 10)
        hotels = []

        # Wait until at least one property card is present
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div[data-testid="property-card"]')))
        cards = self.driver.find_elements(By.CSS_SELECTOR, 'div[data-testid="property-card"]')

        # Loop through cards up to max_results
        for card in cards[:max_results]:
            try:
                name = card.find_element(By.CSS_SELECTOR, 'div[data-testid="title"]').text
            except:
                name = "N/A"
            try:
                price = card.find_element(By.CSS_SELECTOR, 'span[data-testid="price-and-discounted-price"]').text
            except:
                price = "N/A"
            try:
                link = card.find_element(By.CSS_SELECTOR, 'a[data-testid="title-link"]').get_attribute('href')
            except:
                link = "N/A"
            try:
                rating_section = card.find_element(By.CSS_SELECTOR, 'div[data-testid="review-score"]')
                try:
                    rating = rating_section.find_element(By.CSS_SELECTOR, 'div[aria-hidden="true"]').text
                except:
                    rating = rating_section.text.strip()
                    if "new to booking" in rating.lower():
                        rating = "New"
            except:
                rating = "N/A"

            hotels.append({
                'Name': name,
                'Price': price,
                'Link': link,
                'Rating': rating
            })
            time.sleep(3)  # Slow down scraping slightly to avoid blocks

        # Convert list of dicts into DataFrame
        df = pd.DataFrame(hotels)
        os.makedirs("data", exist_ok=True)
        output_path='data/booking_data2.xlsx'
        # Save to Excel with clickable hyperlinks
        with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
            df.to_excel(writer, index=False, sheet_name='Hotels')
            workbook  = writer.book
            worksheet = writer.sheets['Hotels']

            # Replace raw links with clickable "View" text
            for row_num, url in enumerate(df['Link'], start=1):  # start=1 skips header
                if url != "N/A":
                    worksheet.write_url(row_num, df.columns.get_loc('Link'), url, string='View')

        print(f"{len(hotels)} results saved to booking_data2.xlsx.")
