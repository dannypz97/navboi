from playwright.sync_api import sync_playwright

class Executor:
    def __init__(self):
        pass

    def execute(self, action):
        raise NotImplementedError

class PlaywrightExecutor(Executor):
    def __init__(self):
        super().__init__()
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=True)
        self.page = self.browser.new_page()

    def goto(self, url):
        self.page.goto(url)

    def click(self, selector):
        self.page.click(selector)
    
    def select(self, selector, option):
        self.page.select_option(selector, option)
    
    def check(self, selector):
        self.page.check(selector)
    
    def uncheck(self, selector):
        self.page.uncheck(selector)

    def type(self, selector, text):
        self.page.fill(selector, text)

    def screenshot(self, path="screenshot.png"):
        self.page.screenshot(path=path)

    def get_dom(self):
        return self.page.content()

    def close(self):
        self.browser.close()
        self.playwright.stop()
