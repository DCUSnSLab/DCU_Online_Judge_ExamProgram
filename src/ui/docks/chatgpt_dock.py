from PyQt6.QtWidgets import QDockWidget
from PyQt6.QtCore import Qt
from .base_dock import BaseDock
from ...config import settings


class ChatGPTDock(BaseDock):
    """ChatGPT dock - secondary movable dock"""

    def __init__(self, parent=None):
        super().__init__(
            title=settings.chatgpt_dock_title,
            url=settings.chatgpt_url,
            parent=parent
        )

        # ChatGPT: Movable (to split), Closable, BUT NOT Floatable
        self.set_features(
            QDockWidget.DockWidgetFeature.DockWidgetMovable |
            QDockWidget.DockWidgetFeature.DockWidgetClosable
        )
        self.set_allowed_areas(Qt.DockWidgetArea.AllDockWidgetAreas)

        # Initially hidden
        self.close()
