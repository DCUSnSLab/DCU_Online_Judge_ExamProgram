from PyQt6.QtCore import QUrl
from ..config import settings


class NavigationHandler:
    """Handles browser navigation actions"""

    def __init__(self, browser_manager):
        self.browser_manager = browser_manager

    def navigate_home(self):
        """Navigate current browser to its home page"""
        browser = self.browser_manager.get_current_browser()
        if not browser:
            return

        # Determine home URL based on which browser is active
        chatgpt_browser = self.browser_manager.get_browser('chatgpt')
        if browser == chatgpt_browser:
            browser.setUrl(QUrl(settings.chatgpt_url))
        else:
            browser.setUrl(QUrl(settings.dcu_url))

    def go_back(self):
        """Navigate back in current browser"""
        browser = self.browser_manager.get_current_browser()
        if browser:
            browser.back()

    def go_forward(self):
        """Navigate forward in current browser"""
        browser = self.browser_manager.get_current_browser()
        if browser:
            browser.forward()

    def reload(self):
        """Reload current browser"""
        browser = self.browser_manager.get_current_browser()
        if browser:
            browser.reload()
