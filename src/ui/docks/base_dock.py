from PyQt6.QtWidgets import QDockWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl, Qt


class BaseDock(QDockWidget):
    """Base dock widget with browser functionality"""

    def __init__(self, title: str, url: str, parent=None):
        super().__init__(title, parent)
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl(url))
        self.setWidget(self.browser)

    def get_browser(self) -> QWebEngineView:
        """Get the browser instance"""
        return self.browser

    def set_features(self, features: QDockWidget.DockWidgetFeature):
        """Set dock widget features"""
        self.setFeatures(features)

    def set_allowed_areas(self, areas: Qt.DockWidgetArea):
        """Set allowed dock areas"""
        self.setAllowedAreas(areas)
