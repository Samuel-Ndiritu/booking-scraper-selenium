🏨 Booking.com Scraper

Automates hotel searches on Booking.com
 using Selenium WebDriver.
The bot can:

Search destinations and travel dates

Change currency

Adjust guest count

Apply filters (e.g., no prepayment, lowest price first)

Scrape hotel names, prices, ratings, and links

Save results into an Excel file (data/booking_data2.xlsx) with clickable links

📦 Requirements

Python 3.10+ (tested with 3.12)

Google Chrome installed

Install dependencies:

pip install -r requirements.txt


Dependencies include:

selenium – browser automation

webdriver-manager – auto-downloads ChromeDriver

pandas – data handling

openpyxl + xlsxwriter – Excel output

📂 Project Structure
booking_scraper_selenium_bot/
│
├── booking/
│   ├── booking.py              # Main navigation & actions
│   ├── booking_filtrations.py  # Filters (no prepayment, sort by price)
│   ├── get_data.py             # Data scraping & Excel export
│   ├── constants.py            # Config values (URLs, defaults, output file)
│
├── data/
│   └── booking_data2.xlsx      # (Generated output file)
│
├── run_booking.py              # Entry point script
├── requirements.txt
└── README.md

▶️ Usage

Run the bot:

python run_booking.py


By default, it will:

Search hotels in Rwanda

Dates: 2025-09-22 → 2025-09-30

Guests: 3 adults

Apply filters & scrape top 10 results

Save them to data/booking_data2.xlsx

📊 Output

The Excel file contains:

Hotel Name

Price

Rating

Clickable “View” link to the Booking.com hotel page

⚠️ Notes

The script may need selector updates if Booking.com changes its site structure.

Don’t hammer Booking.com with too many requests too quickly — time.sleep() calls are included to slow things down.

Works best on stable internet and latest Chrome version.