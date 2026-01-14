from PyQt6.QtCore import Qt
from enum import Enum


class DockArea(Enum):
    """Dock widget area constants"""
    LEFT = Qt.DockWidgetArea.LeftDockWidgetArea
    RIGHT = Qt.DockWidgetArea.RightDockWidgetArea
    TOP = Qt.DockWidgetArea.TopDockWidgetArea
    BOTTOM = Qt.DockWidgetArea.BottomDockWidgetArea
    ALL = Qt.DockWidgetArea.AllDockWidgetAreas
