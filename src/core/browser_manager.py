from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl


class BrowserManager:
    """Manages browser instances and determines active browser"""

    def __init__(self):
        self.browsers = {}

    def register_browser(self, name: str, browser: QWebEngineView, dock):
        """Register a browser with its associated dock"""
        self.browsers[name] = {
            'browser': browser,
            'dock': dock
        }

    def get_current_browser(self) -> QWebEngineView:
        """Determine which browser is currently active/focused"""
        for name, data in self.browsers.items():
            dock = data['dock']
            browser = data['browser']
            if dock.isVisible() and browser.hasFocus():
                return browser

        # Default to first registered browser (usually DCU)
        if self.browsers:
            first_key = next(iter(self.browsers))
            return self.browsers[first_key]['browser']
        return None

    def get_browser(self, name: str) -> QWebEngineView:
        """Get specific browser by name"""
        if name in self.browsers:
            return self.browsers[name]['browser']
        return None

    def get_dock(self, name: str):
        """Get dock associated with a browser"""
        if name in self.browsers:
            return self.browsers[name]['dock']
        return None
