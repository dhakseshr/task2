from apscheduler.schedulers.background import BackgroundScheduler
import subprocess

def run_scrapers():
    subprocess.run(["scrapy", "runspider", "scraper/cricket_spider.py", "-o", "players.csv"])
    from scraper.icc_scraper import scrape_icc_rankings # Corrected function name
    scrape_icc_rankings()
    from scraper.dynamic_scraper import scrape_dynamic_site
    scrape_dynamic_site()
    subprocess.run(["python", "update_data.py"])

if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_scrapers, 'interval', hours=24)
    scheduler.start()
    print("Scheduler started. Press Ctrl+C to exit.")
    import time
    try:
        while True:
            time.sleep(2)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()