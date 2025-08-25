from booking.booking import Booking
import time

def run_booking():
    """
    Main workflow to automate a Booking.com search.

    Steps:
    - Open Booking.com homepage
    - Close popup if present
    - Change currency to USD
    - Search for a destination (example: Rwanda)
    - Select check-in and check-out dates
    - Set number of adults
    - Apply filters (e.g., price, preferences)
    - Scrape hotel data and save to Excel
    """
    bot = Booking()
    try:
        bot.land_first_page()

        # Handle popup once at the beginning (safety check)
        bot.close_popup_if_present()

        bot.change_currency()
        bot.find_places_to_go('Rwanda')
        bot.select_dates(check_in='2025-09-22', check_out='2025-09-30')
        bot.select_bookings(3)
        bot.click_search()
        bot.apply_filtrations()
        bot.getting_data()

        time.sleep(5)  # Allow results to load fully before closing

    except Exception as e:
        print(f"An error occurred during automation: {e}")

    finally:
        bot.driver.quit()  # Ensure browser closes no matter what

if __name__ == "__main__":
    run_booking()
