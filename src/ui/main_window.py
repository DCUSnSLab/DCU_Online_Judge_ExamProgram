from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtCore import Qt

from ..config import settings
from ..core import BrowserManager, LayoutManager, NavigationHandler
from .docks import DCUDock, ChatGPTDock
from .toolbar import NavigationToolbar


class MainWindow(QMainWindow):
    """Main application window"""

    def __init__(self):
        super().__init__()

        # Initialize managers
        self.browser_manager = BrowserManager()
        self.layout_manager = LayoutManager(self)
        self.navigation_handler = NavigationHandler(self.browser_manager)

        # Setup window
        self.setWindowTitle(settings.window_title)
        self.resize(settings.window_width, settings.window_height)

        # Enable Dock Nesting
        self.setDockOptions(
            QMainWindow.DockOption.AllowTabbedDocks |
            QMainWindow.DockOption.AnimatedDocks
        )

        # No central widget - docks fill the space
        self.setCentralWidget(None)

        # Create docks
        self.setup_docks()

        # Setup toolbar
        self.setup_toolbar()

    def setup_docks(self):
        """Create and configure dock widgets"""
        # DCU Code Dock (Main)
        self.dock_dcu = DCUDock(self)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dock_dcu)
        self.browser_manager.register_browser('dcu', self.dock_dcu.get_browser(), self.dock_dcu)

        # ChatGPT Dock (Secondary)
        self.dock_chatgpt = ChatGPTDock(self)
        self.browser_manager.register_browser('chatgpt', self.dock_chatgpt.get_browser(), self.dock_chatgpt)

        # Connect visibility change
        self.dock_chatgpt.visibilityChanged.connect(self.on_chatgpt_visibility_changed)

    def setup_toolbar(self):
        """Create and configure toolbar"""
        self.toolbar = NavigationToolbar(self.navigation_handler, self)
        self.addToolBar(self.toolbar)

        # Add ChatGPT button
        self.toolbar.add_chatgpt_button(self.open_chatgpt)

        # Add layout toggle button
        self.toolbar.add_layout_button(self.toggle_layout)

    def on_chatgpt_visibility_changed(self, visible: bool):
        """Handle ChatGPT dock visibility changes"""
        self.toolbar.set_layout_button_visible(visible)

    def open_chatgpt(self):
        """Open ChatGPT dock in split view"""
        if not self.dock_chatgpt.isVisible():
            self.dock_chatgpt.show()
            self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_chatgpt)

    def toggle_layout(self):
        """Toggle between split and tabbed layout"""
        self.layout_manager.toggle_layout(self.dock_dcu, self.dock_chatgpt)
