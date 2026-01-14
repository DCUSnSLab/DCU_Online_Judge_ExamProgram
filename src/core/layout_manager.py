from PyQt6.QtCore import Qt


class LayoutManager:
    """Manages dock layout toggling between split and tabbed views"""

    def __init__(self, main_window):
        self.main_window = main_window

    def toggle_layout(self, primary_dock, secondary_dock):
        """Toggle between tabbed and split layout"""
        if not secondary_dock.isVisible():
            self.show_split(primary_dock, secondary_dock)
            return

        # Check if currently tabbed
        is_tabbed = secondary_dock in self.main_window.tabifiedDockWidgets(primary_dock)

        if is_tabbed:
            self.show_split(primary_dock, secondary_dock)
        else:
            self.show_tabbed(primary_dock, secondary_dock)

    def show_split(self, primary_dock, secondary_dock):
        """Show docks in split view"""
        self.main_window.removeDockWidget(secondary_dock)
        self.main_window.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, secondary_dock)
        secondary_dock.show()

    def show_tabbed(self, primary_dock, secondary_dock):
        """Show docks in tabbed view"""
        self.main_window.tabifyDockWidget(primary_dock, secondary_dock)
        secondary_dock.show()
        secondary_dock.raise_()
