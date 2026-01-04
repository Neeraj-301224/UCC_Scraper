# UCC Filing Scraper

A production-ready web scraper for state UCC (Uniform Commercial Code) filing portals. Built with Playwright, featuring date-range filtering, pagination support, and comprehensive anti-bot evasion techniques.

## Quick Start

1. **Install dependencies:**
   ```bash
   python setup.py
   ```

2. **Run the scraper:**
   ```bash
   python main.py --start-date 2024-01-01 --end-date 2024-01-07 --state "New York"
   ```

## Project Structure

```
scraping/
├── src/                    # Source code
│   ├── __init__.py
│   └── ucc_scraper.py     # Main scraper implementation
├── docs/                   # Documentation
│   ├── README.md          # Full documentation
│   └── CUSTOMIZATION_GUIDE.md  # Customization guide
├── examples/               # Example scripts
│   └── example_usage.py   # Usage examples
├── main.py                # Command-line entry point
├── setup.py               # Setup script
├── requirements.txt       # Python dependencies
└── .gitignore            # Git ignore rules
```

## Documentation

- **[Full Documentation](docs/README.md)** - Complete usage guide, features, and troubleshooting
- **[Customization Guide](docs/CUSTOMIZATION_GUIDE.md)** - How to customize the scraper for specific portals

## Features

- ✅ Date-range filtering
- ✅ Automatic pagination
- ✅ Anti-bot evasion (user-agent rotation, randomized delays, stealth mode)
- ✅ Structured JSON output
- ✅ Comprehensive error handling and logging
- ✅ Support for New York, Florida, and Massachusetts

## Requirements

- Python 3.8+
- Playwright browser binaries

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

# Or use the setup script
python setup.py
```

## Usage

### Command Line

```bash
python main.py --start-date 2024-01-01 --end-date 2024-01-07 --state "New York"
```

### Programmatic

```python
from src.ucc_scraper import UCCScraper

scraper = UCCScraper(state="New York", headless=True)
filings = scraper.scrape("2024-01-01", "2024-01-07")
scraper.save_results('filings.json')
```

## Output

The scraper generates:
- `filings.json` - Structured JSON with all filing data
- `scraper.log` - Detailed logs

## Notes

- The scraper framework is ready but requires customization of selectors based on actual portal structure
- See `docs/CUSTOMIZATION_GUIDE.md` for customization instructions
- Ensure compliance with portal terms of service and applicable laws

## License

This project is provided as-is for testing and evaluation purposes.

