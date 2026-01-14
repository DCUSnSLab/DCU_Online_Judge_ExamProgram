from PyQt6.QtWidgets import QToolBar
from PyQt6.QtGui import QAction


class NavigationToolbar(QToolBar):
    """Navigation toolbar with browser controls"""

    def __init__(self, navigation_handler, parent=None):
        super().__init__("Navigation", parent)
        self.navigation_handler = navigation_handler
        self.layout_btn = None
        self.setup_actions()

    def setup_actions(self):
        """Setup toolbar actions"""
        # Back button
        back_btn = QAction("Back", self)
        back_btn.triggered.connect(self.navigation_handler.go_back)
        self.addAction(back_btn)

        # Forward button
        forward_btn = QAction("Forward", self)
        forward_btn.triggered.connect(self.navigation_handler.go_forward)
        self.addAction(forward_btn)

        # Reload button
        reload_btn = QAction("Reload", self)
        reload_btn.triggered.connect(self.navigation_handler.reload)
        self.addAction(reload_btn)

        # Home button
        home_btn = QAction("Home", self)
        home_btn.triggered.connect(self.navigation_handler.navigate_home)
        self.addAction(home_btn)

        # Separator
        self.addSeparator()

    def add_chatgpt_button(self, callback):
        """Add ChatGPT toggle button"""
        chatgpt_btn = QAction("ChatGPT", self)
        chatgpt_btn.triggered.connect(callback)
        self.addAction(chatgpt_btn)

    def add_layout_button(self, callback):
        """Add layout toggle button"""
        self.layout_btn = QAction("Switch Layout", self)
        self.layout_btn.triggered.connect(callback)
        self.layout_btn.setVisible(False)  # Initially hidden
        self.addAction(self.layout_btn)
        return self.layout_btn

    def set_layout_button_visible(self, visible: bool):
        """Set layout button visibility"""
        if self.layout_btn:
            self.layout_btn.setVisible(visible)
