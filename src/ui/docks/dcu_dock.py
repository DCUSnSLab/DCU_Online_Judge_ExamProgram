from PyQt6.QtWidgets import QDockWidget
from PyQt6.QtCore import Qt
from .base_dock import BaseDock
from ...config import settings


class DCUDock(BaseDock):
    """DCU Code dock - main static dock"""

    def __init__(self, parent=None):
        super().__init__(
            title=settings.dcu_dock_title,
            url=settings.dcu_url,
            parent=parent
        )

        # DCU Code is static: Cannot move, cannot close, cannot float
        self.set_features(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
        self.set_allowed_areas(Qt.DockWidgetArea.LeftDockWidgetArea)
