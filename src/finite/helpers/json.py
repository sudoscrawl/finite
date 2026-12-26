import json
from pathlib import Path

import platformdirs


class JSONConfig:
    def __init__(self, config_file: Path):
        self.config_file = config_file
        self.config_data = {}
        self.load()

    def load(self):
        if self.config_file.exists():
            with open(self.config_file, "r") as f:
                self.config_data = json.load(f)
        else:
            self.config_data = {}

    def save(self):
        self.config_file.parent.mkdir(parents=True, exist_ok=True)

        with open(self.config_file, "w") as f:
            json.dump(self.config_data, f, indent=4)

    def set(self, key: str, value):
        self.config_data[key] = value
        self.save()

    def get(self, key: str):
        return self.config_data.get(key)


config_dir = Path(platformdirs.user_config_dir("finite"))
json_config = JSONConfig(config_dir / "config.json")
