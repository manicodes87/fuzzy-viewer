from platformdirs import user_config_dir
from pathlib import Path
import shutil


class ConfigManager:
    instance: ConfigManager | None = None

    def __new__(self):
        if self.instance is None:
            self.instance = super().__new__(self)

        return self

    def create_config_folder(self) -> Path:
        CONFIG_DIR = Path(user_config_dir("fuzzy-viewer", "manicodes87"))
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)

        return CONFIG_DIR

    def check_config_folder(self) -> bool:
        path = Path(user_config_dir("fuzzy-viewer", "manicodes87"))
        if path.exists():
            return True

        return False

    def get_config_folder(self) -> Path:
        if self.check_config_folder():
            return Path(user_config_dir("fuzzy-viewer", "manicodes87"))

        return self.create_config_folder()

    def get_indexing_dir(self) -> Path:
        CONFIG_PATH: Path = self.get_config_folder()

        return CONFIG_PATH / "indexing.json"

    def setup(self):
        INDEXING_DIR = self.get_indexing_dir()

        if Path.exists(INDEXING_DIR):
            return

        indexing_json_path = Path(__file__).parent / "indexing.json"
        shutil.copy2(indexing_json_path, INDEXING_DIR)
