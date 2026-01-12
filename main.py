import sys
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QVBoxLayout, QWidget, QDockWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtGui import QAction, QIcon

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DCU Code Program")
        self.resize(1200, 800)
        
        # Enable Dock Nesting for splitting
        self.setDockOptions(QMainWindow.DockOption.AllowTabbedDocks | QMainWindow.DockOption.AnimatedDocks)
        
        # We don't use a central widget, we use Docks for everything
        # But QMainWindow requires a central widget effectively, or just Docks filling space.
        # To make Docks fill the whole space without a central widget gap:
        self.setCentralWidget(None)

        # 1. DCU Code Dock (Main)
        self.browser_dcu = QWebEngineView()
        self.browser_dcu.setUrl(QUrl("https://code.cu.ac.kr"))
        
        self.dock_dcu = QDockWidget("DCU Code", self)
        self.dock_dcu.setWidget(self.browser_dcu)
        # DCU Code is static: Cannot move, cannot close, cannot float
        self.dock_dcu.setFeatures(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
        self.dock_dcu.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea) # Force it to stay left (or just all?)
        
        # Add DCU Dock initially
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dock_dcu)

        # 2. ChatGPT Dock (Secondary)
        self.browser_chatgpt = QWebEngineView()
        self.browser_chatgpt.setUrl(QUrl("https://chatgpt.com"))
        
        self.dock_chatgpt = QDockWidget("ChatGPT", self)
        self.dock_chatgpt.setWidget(self.browser_chatgpt)
        # ChatGPT: Movable (to split), Closable, BUT NOT Floatable (must stay in window)
        self.dock_chatgpt.setFeatures(QDockWidget.DockWidgetFeature.DockWidgetMovable | QDockWidget.DockWidgetFeature.DockWidgetClosable)
        self.dock_chatgpt.setAllowedAreas(Qt.DockWidgetArea.AllDockWidgetAreas)
        self.dock_chatgpt.close() # Initially hidden
        
        # Connect visibility change to update toolbar
        self.dock_chatgpt.visibilityChanged.connect(self.update_layout_btn_visibility)

        # Setup Toolbar
        self.setup_toolbar()

    def update_layout_btn_visibility(self, visible):
        if hasattr(self, 'layout_btn'):
            self.layout_btn.setVisible(visible)

    def setup_toolbar(self):
        toolbar = QToolBar("Navigation")
        self.addToolBar(toolbar)

        # Back
        back_btn = QAction("Back", self)
        back_btn.triggered.connect(lambda: self.current_browser().back() if self.current_browser() else None)
        toolbar.addAction(back_btn)

        # Forward
        forward_btn = QAction("Forward", self)
        forward_btn.triggered.connect(lambda: self.current_browser().forward() if self.current_browser() else None)
        toolbar.addAction(forward_btn)

        # Reload
        reload_btn = QAction("Reload", self)
        reload_btn.triggered.connect(lambda: self.current_browser().reload() if self.current_browser() else None)
        toolbar.addAction(reload_btn)

        # Home
        home_btn = QAction("Home", self)
        home_btn.triggered.connect(self.navigate_home)
        toolbar.addAction(home_btn)

        # Separator
        toolbar.addSeparator()

        # ChatGPT
        chatgpt_btn = QAction("ChatGPT", self)
        chatgpt_btn.triggered.connect(self.open_chatgpt)
        toolbar.addAction(chatgpt_btn)

        # Layout Toggle
        self.layout_btn = QAction("Switch Layout", self)
        self.layout_btn.triggered.connect(self.toggle_layout)
        self.layout_btn.setVisible(False) # Initially hidden
        toolbar.addAction(self.layout_btn)

    def current_browser(self):
        # Determine which browser is active / focused
        # If ChatGPT dock is visible and has focus (or child has focus), use it.
        if self.dock_chatgpt.isVisible() and self.dock_chatgpt.widget().hasFocus():
            return self.browser_chatgpt
        return self.browser_dcu

    def navigate_home(self):
        browser = self.current_browser()
        if browser == self.browser_chatgpt:
             browser.setUrl(QUrl("https://chatgpt.com"))
        else:
             browser.setUrl(QUrl("https://code.cu.ac.kr"))

    def open_chatgpt(self):
        if not self.dock_chatgpt.isVisible():
            self.dock_chatgpt.show()
            # Default to Split
            self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_chatgpt)

    def toggle_layout(self):
        if not self.dock_chatgpt.isVisible():
             self.open_chatgpt()
             return

        # Check if currently tabbed with DCU dock
        is_tabbed = self.dock_chatgpt in self.tabifiedDockWidgets(self.dock_dcu)
        
        if is_tabbed:
            # Switch to Split (Right)
            self.removeDockWidget(self.dock_chatgpt) # Detach first ensures clean move
            self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_chatgpt)
            self.dock_chatgpt.show()
        else:
            # Switch to Tabs (Stack on DCU)
            self.tabifyDockWidget(self.dock_dcu, self.dock_chatgpt)
            self.dock_chatgpt.show()
            self.dock_chatgpt.raise_()

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("DCU Code Program")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
