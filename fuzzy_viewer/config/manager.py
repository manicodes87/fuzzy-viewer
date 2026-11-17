from platformdirs import user_config_dir
from pathlib import Path


def create_config_folder() -> Path:
    CONFIG_DIR = Path(user_config_dir("fuzzy-viewer", "manicodes87"))
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    return CONFIG_DIR


def check_config_folder() -> bool:
    path = Path(user_config_dir("fuzzy-viewer", "manicodes87"))
    if path.exists():
        return True

    return False


def get_config_folder() -> Path:
    if check_config_folder():
        return Path(user_config_dir("fuzzy-viewer", "manicodes87"))

    return create_config_folder()
