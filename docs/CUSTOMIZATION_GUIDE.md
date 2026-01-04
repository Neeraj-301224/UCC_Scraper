# Customization Guide

This guide will help you customize the scraper once you do.

## Quick Start

1. **Install dependencies:**
   ```bash
   python setup.py
   ```

2. **Run the scraper in headed mode to inspect the portal:**
   ```bash
   python main.py --start-date 2024-01-01 --end-date 2024-01-07 --headed
   ```

3. **Inspect the HTML structure** using browser DevTools (F12)

4. **Update selectors** in `src/ucc_scraper.py` based on what you find

## Key Methods to Customize

### 1. Base URL (`__init__` method in `src/ucc_scraper.py`)

Update the `state_urls` dictionary with the actual portal URLs:

```python
state_urls = {
    "New York": "https://actual-ny-portal-url.com"
}
```

### 2. Date Range Navigation (`_navigate_to_search_page` method in `src/ucc_scraper.py`)

Find the actual selectors for date input fields:

1. Open the portal in a browser
2. Right-click on the start date field → Inspect
3. Note the `id`, `name`, or `class` attribute
4. Update the `date_selectors` list

Example:
```python
# If the actual selector is:
# <input id="startDate" type="date" />

# Update to:
start_date_element = page.query_selector('#startDate')
start_date_element.fill(start_date)
```

### 3. Search Submission (`_navigate_to_search_page` method in `src/ucc_scraper.py`)

Find the submit/search button selector:

```python
# Example if button has id="searchBtn"
submit_button = page.query_selector('#searchBtn')
submit_button.click()
```

### 4. Results Extraction (`_extract_filings_from_page` method in `src/ucc_scraper.py`)

Identify how results are displayed:

- **Table format**: Look for `<table>` with `<tr>` rows
- **List format**: Look for `<div>` or `<li>` elements with classes
- **Card format**: Look for container divs

Update `result_selectors`:
```python
# Example for table:
rows = page.query_selector_all('table#results tbody tr')

# Example for div list:
rows = page.query_selector_all('div.result-item')
```

### 5. Data Extraction (`_extract_filing_data` method in `src/ucc_scraper.py`)

Map the HTML structure to fields:

```python
# Example if structure is:
# <tr>
#   <td><a href="...">FILING-123</a></td>  <!-- Filing number -->
#   <td>2024-01-15</td>                     <!-- Filing date -->
#   <td>ABC Corp</td>                       <!-- Debtor name -->
#   <td>123 Main St</td>                    <!-- Debtor address -->
# </tr>

filing["filing_number"] = row.query_selector('td:first-child a').inner_text()
filing["filing_date"] = row.query_selector('td:nth-child(2)').inner_text()
filing["debtor_name"] = row.query_selector('td:nth-child(3)').inner_text()
filing["debtor_address"] = row.query_selector('td:nth-child(4)').inner_text()
```

**For detailed fields** (secured_party, collateral), you may need to:
- Click into a detail page
- Extract from a modal/popup
- Parse from a description field

Example for detail page:
```python
# Click to view details
detail_link = row.query_selector('a.detail-link')
detail_link.click()
page.wait_for_load_state('networkidle')

# Extract from detail page
filing["secured_party"] = page.query_selector('#secured-party').inner_text()
filing["collateral"] = page.query_selector('#collateral').inner_text()

# Go back
page.go_back()
page.wait_for_load_state('networkidle')
```

### 6. Pagination (`_has_next_page` and `_go_to_next_page` methods in `src/ucc_scraper.py`)

Find the next page button:

```python
# Common patterns:
# - Link with text "Next"
# - Button with aria-label="Next page"
# - Link with class "next" or "pagination-next"

# Example:
next_button = page.query_selector('a.pagination-next:not(.disabled)')
if next_button:
    next_button.click()
```

## Testing Your Customizations

1. **Start with headed mode** to see what's happening:
   ```bash
   python main.py --start-date 2024-01-01 --end-date 2024-01-07 --headed
   ```

2. **Check the logs**:
   - After first run, inspect `scraper.log`
   - Use this to understand what's happening

3. **Test incrementally**:
   - First get navigation working
   - Then get one page of results
   - Then get pagination working
   - Finally, refine data extraction

4. **Use browser DevTools**:
   - Console: Test selectors with `document.querySelector()`
   - Elements: Inspect HTML structure
   - Network: Monitor requests to understand API calls (if any)

## Common Portal Patterns

### Pattern 1: Form-Based Search
- Portal has a search form with date inputs
- Submit button triggers search
- Results appear below or on new page

### Pattern 2: AJAX/API-Based
- Portal uses JavaScript to fetch results
- May need to wait for specific elements
- Might need to intercept network requests

### Pattern 3: Multi-Step Process
- Step 1: Select search type
- Step 2: Enter date range
- Step 3: View results

### Pattern 4: CAPTCHA/Verification
- May require manual intervention
- Consider using services like 2Captcha
- Or run in headed mode for manual solving

## Debugging Tips

1. **Add logging**:
   ```python
   logger.info(f"Found element: {element.inner_html()}")
   ```

2. **Take screenshots**:
   ```python
   page.screenshot(path='debug.png')
   ```

3. **Slow down**:
   ```python
   scraper = UCCScraper(min_delay=5.0, max_delay=10.0)
   ```

4. **Check for errors** in `scraper.log`

5. **Use Playwright's inspector**:
   ```bash
   PLAYWRIGHT_DEBUG=1 python main.py ...
   ```

## Handling Edge Cases

### Empty Results
The scraper already handles this, but you may want to add:
```python
if len(page_filings) == 0:
    logger.warning("No filings found - may be end of results or error")
    # Take screenshot for debugging
    page.screenshot(path='empty_results.png')
```

### Rate Limiting
If you get blocked:
- Increase delays
- Add more randomization
- Use proxies
- Rotate user agents more frequently

### Dynamic Content
If content loads via JavaScript:
```python
# Wait for specific element
page.wait_for_selector('.results-table', timeout=30000)

# Or wait for network to be idle
page.wait_for_load_state('networkidle')
```

## Getting Help

1. Check `scraper.log` for detailed error messages
2. Inspect `scraper.log` to understand what's happening
3. Run in headed mode to see what's happening visually
4. Use browser DevTools to test selectors before coding

## Next Steps

Once you have portal access:
1. Run the scraper in headed mode
2. Inspect the HTML structure
3. Update selectors one method at a time
4. Test after each change
5. Iterate until all fields are extracted correctly

