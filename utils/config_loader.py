from pathlib import Path
import yaml


def load_config(config_path: str = "config/config.yaml") -> dict:
    path = Path(config_path)
    if not path.is_absolute() and not path.exists():
        project_root = Path(__file__).resolve().parent.parent
        path = project_root / config_path

    with open(path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config
