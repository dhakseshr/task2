# ICC Rankings Scraper (Playwright, robust table selector)
from playwright.sync_api import sync_playwright
import csv

ICC_URL = "https://www.icc-cricket.com/rankings/batting/mens/odi"

def scrape_icc_rankings():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(ICC_URL, timeout=60000)
        # Accept cookies if popup appears
        try:
            page.wait_for_selector('button:has-text("Accept")', timeout=5000)
            page.click('button:has-text("Accept")')
        except Exception:
            pass
        # Wait for the rankings table or any table to load
        found_table = False
        try:
            page.wait_for_selector('.si-table', timeout=15000)
            found_table = True
        except Exception:
            try:
                page.wait_for_selector('table', timeout=15000)
                found_table = True
            except Exception:
                print("Could not find any table, saving HTML for debugging.")
                with open("../icc_debug.html", "w", encoding="utf-8") as f:
                    f.write(page.content())
        players = []
        if found_table:
            # Try new ICC selectors first
            table = page.query_selector('.si-table') or page.query_selector('table')
            rows = []
            if table:
                # Try ICC specific row selector
                rows = table.query_selector_all('.si-table-row')
                if not rows:
                    # Fallback to generic tr selector
                    rows = table.query_selector_all('tbody tr')
            if rows:
                for row in rows:
                    try:
                        # ICC specific columns
                        cols = row.query_selector_all('.si-table-data')
                        if len(cols) >= 4:
                            rank = cols[0].inner_text().strip()
                            name = cols[2].inner_text().strip()
                            team = cols[1].inner_text().strip()
                            rating = cols[3].inner_text().strip()
                        else:
                            # Fallback to generic td columns
                            cols = row.query_selector_all('td')
                            if len(cols) < 4:
                                continue
                            rank = cols[0].inner_text().strip()
                            name = cols[1].inner_text().strip()
                            team = cols[2].inner_text().strip()
                            rating = cols[3].inner_text().strip()
                        players.append({
                            'Rank': rank,
                            'Name': name,
                            'Team': team,
                            'Rating': rating
                        })
                    except Exception:
                        continue
        if not players:
            print("No player rows found. Saving page HTML for debugging.")
            with open("../icc_debug.html", "w", encoding="utf-8") as f:
                f.write(page.content())
        # Write to CSV
    with open("c:/Users/dhaks/Downloads/task2/icc_players.csv", "w", newline='', encoding="utf-8") as csvfile:
            fieldnames = ['Rank', 'Name', 'Team', 'Rating']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for player in players:
                writer.writerow(player)
    print(f"icc_players.csv created with {len(players)} players.")
    browser.close()

if __name__ == "__main__":
    scrape_icc_rankings()