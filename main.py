from core.browser import BrowserManager
from core.session import SessionManager
from scraper.quotes_scraper import QuotesScraper
from utils.logger import setup_logger
from utils.file_handler import save_to_csv
import config

def main():
    logger = setup_logger()

    browser_manager = BrowserManager(headless=config.HEADLESS, logger=logger)
    browser = browser_manager.start()

    session_manager = SessionManager(browser, logger, config.SESSION_FILE)
    context = session_manager.create_context()

    page = context.new_page()

    # If no saved session → login and save it
    if not context.storage_state():
        session_manager.login(
            page,
            config.LOGIN_URL,
            config.USERNAME,
            config.PASSWORD
        )
        session_manager.save_session(context)

    scraper = QuotesScraper(page, config.WAIT_TIME, logger)
    data = scraper.scrape(config.BASE_URL)

    save_to_csv(data, config.OUTPUT_FILE, logger)

    browser_manager.close()
    logger.info(f"Scraped {len(data)} quotes")

if __name__ == "__main__":
    main()
