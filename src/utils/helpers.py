from PyQt6.QtCore import QUrl


def create_url(url_string: str) -> QUrl:
    """Create QUrl from string, ensuring proper format"""
    if not url_string.startswith(('http://', 'https://')):
        url_string = 'http://' + url_string
    return QUrl(url_string)
