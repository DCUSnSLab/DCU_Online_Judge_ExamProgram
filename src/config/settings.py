import os
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings:
    """Application settings with environment support"""

    def __init__(self):
        # Load .env file FIRST before reading environment variables
        self._load_env_file()

        self.env = os.getenv('ENV', 'development')
        self.is_development = self.env == 'development'
        self.is_production = self.env == 'production'

        # URLs
        self.dcu_url = os.getenv('DCU_CODE_URL', self._default_dcu_url())
        self.chatgpt_url = 'https://chatgpt.com'  # Fixed URL

        # Window settings
        self.window_title = "DCU Code Program"
        self.window_width = int(os.getenv('WINDOW_WIDTH', '1200'))
        self.window_height = int(os.getenv('WINDOW_HEIGHT', '800'))

        # Dock settings
        self.dcu_dock_title = "DCU Code"
        self.chatgpt_dock_title = "ChatGPT"

    def _default_dcu_url(self):
        """Get default DCU URL based on environment"""
        if self.env == 'production':
            return 'https://dcucode.dcu.ac.kr'
        return 'http://localhost:1024'

    def _load_env_file(self):
        """Load .env file if exists"""
        env_file = BASE_DIR / '.env'
        if env_file.exists():
            with open(env_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            os.environ[key.strip()] = value.strip()


# Initialize settings
settings = Settings()
