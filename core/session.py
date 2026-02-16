import os

class SessionManager:
    def __init__(self, browser, logger, session_file):
        self.browser = browser
        self.logger = logger
        self.session_file = session_file

    def create_context(self):
        # If session exists → reuse it
        if os.path.exists(self.session_file):
            self.logger.info("Using saved session")
            return self.browser.new_context(storage_state=self.session_file)

        self.logger.info("Creating new session")
        return self.browser.new_context()

    def save_session(self, context):
        context.storage_state(path=self.session_file)
        self.logger.info("Session saved")

    def login(self, page, login_url, username, password):
        self.logger.info("Logging in...")

        page.goto(login_url)
        page.fill("input[name='username']", username)
        page.fill("input[name='password']", password)
        page.click("input[type='submit']")

        page.wait_for_load_state("networkidle")
        self.logger.info("Login completed")
