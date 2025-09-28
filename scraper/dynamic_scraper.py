from playwright.sync_api import sync_playwright
import pandas as pd



def scrape_dynamic_site():
    url = "https://stats.espncricinfo.com/ci/engine/stats/index.html?class=1;template=results;type=batting"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(url)
            page.wait_for_selector('table.engineTable')
            rows = page.query_selector_all('table.engineTable tr.data1')
            players = []
            for row in rows:
                name = row.query_selector('td a').inner_text() if row.query_selector('td a') else None
                matches = row.query_selector('td:nth-child(5)').inner_text() if row.query_selector('td:nth-child(5)') else None
                runs = row.query_selector('td:nth-child(7)').inner_text() if row.query_selector('td:nth-child(7)') else None
                average = row.query_selector('td:nth-child(9)').inner_text() if row.query_selector('td:nth-child(9)') else None
                players.append({'name': name, 'matches': matches, 'runs': runs, 'average': average})
            pd.DataFrame(players).to_csv('dynamic_players.csv', index=False)
            browser.close()
            print(f"dynamic_players.csv created with {len(players)} players.")
    except Exception as e:
        print(f"Error scraping dynamic site: {e}")
        pd.DataFrame([]).to_csv('dynamic_players.csv', index=False)
        print("dynamic_players.csv created as empty file.")

if __name__ == "__main__":
    scrape_dynamic_site()
