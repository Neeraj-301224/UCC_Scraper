# UCC Filing Scraper

A web scraper for state UCC (Uniform Commercial Code) filing portals. Built with Playwright, featuring date-range filtering, pagination support, and comprehensive anti-bot evasion techniques.

## Features

- **Date-Range Filtering**: Scrape filings within a specific date range (start_date to end_date)
- **Automatic Pagination**: Crawls through all pages until results are exhausted
- **Anti-Bot Evasion**: 
  - Randomized user agents and headers
  - Randomized delays between requests
  - Fresh browser context per run
  - Stealth mode with automation detection bypass
  - Optional proxy support
- **Structured Data Extraction**: Extracts all required fields in clean JSON format
- **Error Handling**: Robust exception handling and recovery mechanisms
- **Logging**: Comprehensive logging to both file and console

## Supported States

- New York

*Note: The scraper framework is ready, but you may need to customize selectors and URL patterns based on the actual portal structure.*

## Requirements

- Python 3.8+
- Playwright browser binaries

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

## Usage

### Basic Usage

Scrape filings for the last 7 days:

```bash
python main.py --start-date 2024-01-01 --end-date 2024-01-07 --state "New York"
```

### Command Line Options

```
--state          State to scrape (New York, Florida, or Massachusetts)
--start-date     Start date in YYYY-MM-DD format (required)
--end-date       End date in YYYY-MM-DD format (required)
--base-url       Custom base URL for the UCC portal (optional)
--headless       Run browser in headless mode (default: True)
--headed         Run browser in headed mode (for debugging)
--proxy          Proxy server URL (e.g., http://proxy:port)
--output         Output JSON file path (default: filings.json)
--max-pages      Maximum number of pages to scrape (default: 1000)
```

### Examples

**Scrape New York filings for a specific date range:**
```bash
python main.py --state "New York" --start-date 2024-01-01 --end-date 2024-01-31
```

**Run in headed mode (visible browser) for debugging:**
```bash
python main.py --start-date 2024-01-01 --end-date 2024-01-07 --headed
```

**Use a proxy:**
```bash
python main.py --start-date 2024-01-01 --end-date 2024-01-07 --proxy http://proxy.example.com:8080
```

**Custom output file:**
```bash
python main.py --start-date 2024-01-01 --end-date 2024-01-07 --output my_filings.json
```

### Programmatic Usage

You can also use the scraper as a Python module:

```python
from src.ucc_scraper import UCCScraper
from datetime import datetime, timedelta

# Calculate date range (last 7 days)
end_date = datetime.now()
start_date = end_date - timedelta(days=7)

# Create scraper instance
scraper = UCCScraper(
    state="New York",
    headless=True,
    min_delay=2.0,
    max_delay=5.0
)

# Run scraper
filings = scraper.scrape(
    start_date=start_date.strftime('%Y-%m-%d'),
    end_date=end_date.strftime('%Y-%m-%d'),
    max_pages=1000
)

# Save results
scraper.save_results('filings.json')

print(f"Scraped {len(filings)} filings")
```

## Output Format

The scraper generates a JSON file (`filings.json` by default) with the following structure:

```json
[
  {
    "filing_number": "2024-001234",
    "filing_date": "2024-01-15",
    "debtor_name": "ABC Corporation",
    "debtor_address": "123 Main St, New York, NY 10001",
    "secured_party": "XYZ Bank",
    "collateral": "Equipment and inventory",
    "state": "New York",
    "source_url": "https://www.dos.ny.gov/corps/ucc_search.html"
  },
  ...
]
```

## Customization

The scraper is designed to be easily customizable for different state portals. You may need to modify:

1. **Base URLs**: Update the `state_urls` dictionary in `__init__` method
2. **Date Field Selectors**: Adjust selectors in `_navigate_to_search_page` method
3. **Data Extraction**: Customize `_extract_filing_data` method based on actual HTML structure
4. **Pagination**: Modify `_has_next_page` and `_go_to_next_page` methods if needed

### Finding the Right Selectors

1. Open the portal website in a browser
2. Use browser DevTools (F12) to inspect elements
3. Identify the selectors for:
   - Date input fields
   - Search/submit button
   - Results table/list
   - Next page button
   - Data fields (filing number, date, debtor name, etc.)
4. Update the corresponding methods in `src/ucc_scraper.py`

## Anti-Bot Features

The scraper includes multiple anti-bot evasion techniques:

1. **User Agent Rotation**: Randomly selects from a pool of realistic user agents
2. **Header Randomization**: Sets realistic browser headers
3. **Random Delays**: Waits random intervals between requests (2-5 seconds by default)
4. **Stealth Mode**: Injects JavaScript to hide automation indicators
5. **Fresh Context**: Creates a new browser context for each run
6. **Proxy Support**: Optional proxy rotation for additional anonymity

## Error Handling

The scraper includes comprehensive error handling for:

- Network timeouts
- Page load failures
- Missing elements
- Rate limiting
- Empty result pages
- Navigation errors

All errors are logged to `scraper.log` for debugging.

## Logging

Logs are written to both:
- Console (stdout)
- File (`scraper.log`)

Log levels include INFO, WARNING, and ERROR messages.

## Troubleshooting

### Browser Installation Issues

If Playwright browsers are not installed:
```bash
playwright install chromium
```

### No Results Found

1. Verify the portal URL is correct
2. Check if date format matches portal requirements
3. Run in headed mode (`--headed`) to see what's happening
4. Check the logs in `scraper.log` for details
5. Update selectors in the code based on actual HTML structure

### Timeout Errors

- Increase timeout values in the code if the portal is slow
- Check your internet connection
- Try running in headed mode to see if there are CAPTCHAs or other blockers

### Rate Limiting

- Increase delay ranges (`min_delay` and `max_delay`)
- Use proxy rotation
- Reduce scraping frequency

## Project Structure

```
scraping/
├── src/
│   ├── __init__.py
│   └── ucc_scraper.py      # Main scraper implementation
├── docs/
│   ├── README.md          # This file
│   └── CUSTOMIZATION_GUIDE.md  # Customization instructions
├── examples/
│   └── example_usage.py   # Example usage scripts
├── main.py                # Command-line entry point
├── setup.py               # Setup script
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── filings.json          # Output file (generated)
└── scraper.log           # Log file (generated)
```

## Notes

- **Portal Access**: This scraper assumes you have access to the UCC filing portals. Some portals may require authentication or have specific access requirements.
- **Selector Customization**: The provided selectors are generic patterns. You'll need to customize them based on the actual portal HTML structure.
- **Rate Limiting**: Be respectful of the portal's resources. Adjust delays as needed.
- **Legal Compliance**: Ensure your scraping activities comply with the portal's terms of service and applicable laws.

## License

This project is provided as-is for testing and evaluation purposes.

## Support

For issues or questions:
1. Check the logs in `scraper.log`
2. Run in headed mode to debug visually
3. Customize selectors based on the actual portal structure

