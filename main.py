#!/usr/bin/env python3
"""
Main entry point for the UCC Filing Scraper.
This script provides a command-line interface to the scraper.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.ucc_scraper import UCCScraper
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def main():
    """
    Main entry point for the scraper.
    
    Example usage:
        python main.py --start-date 2024-01-01 --end-date 2024-01-07 --state "New York"
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='UCC Filing Scraper')
    parser.add_argument('--state', default='New York', 
                       choices=['New York', 'Florida', 'Massachusetts'],
                       help='State to scrape (default: New York)')
    parser.add_argument('--start-date', required=True,
                       help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end-date', required=True,
                       help='End date (YYYY-MM-DD)')
    parser.add_argument('--base-url', default=None,
                       help='Base URL of the UCC portal (optional)')
    parser.add_argument('--headless', action='store_true', default=True,
                       help='Run browser in headless mode (default: True)')
    parser.add_argument('--headed', action='store_false', dest='headless',
                       help='Run browser in headed mode')
    parser.add_argument('--proxy', default=None,
                       help='Proxy server URL (e.g., http://proxy:port)')
    parser.add_argument('--output', default='filings.json',
                       help='Output JSON file (default: filings.json)')
    parser.add_argument('--max-pages', type=int, default=1000,
                       help='Maximum pages to scrape (default: 1000)')
    
    args = parser.parse_args()
    
    # Validate dates
    try:
        start_date_obj = datetime.strptime(args.start_date, '%Y-%m-%d')
        end_date_obj = datetime.strptime(args.end_date, '%Y-%m-%d')
        
        if start_date_obj > end_date_obj:
            raise ValueError("Start date must be before end date")
        
        # Format dates for portal (adjust format if needed)
        start_date = args.start_date
        end_date = args.end_date
        
    except ValueError as e:
        logger.error(f"Invalid date format: {e}")
        logger.error("Please use YYYY-MM-DD format")
        return 1
    
    # Create scraper instance
    scraper = UCCScraper(
        state=args.state,
        base_url=args.base_url,
        headless=args.headless,
        proxy=args.proxy
    )
    
    try:
        # Run scraper
        filings = scraper.scrape(start_date, end_date, max_pages=args.max_pages)
        
        # Save results
        scraper.save_results(args.output)
        
        logger.info(f"Successfully scraped {len(filings)} filings")
        logger.info(f"Results saved to {args.output}")
        
    except Exception as e:
        logger.error(f"Scraping failed: {e}", exc_info=True)
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

