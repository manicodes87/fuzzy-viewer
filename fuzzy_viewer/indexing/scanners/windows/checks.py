import json
from pathlib import Path


def checkWindowsConfig(config: Path):
    try:
        with Path.open(config, "r") as indexing_json:
            indexing_config: dict = json.load(indexing_json)

            exception_list = []

            for key in filter(lambda k: "windows" in k, indexing_config.keys()):
                exception_list.extend(indexing_config[key])

            exception_list.extend(indexing_config["excluded_dir_names"])

            return map(lambda k: k.casefold(), exception_list)
    except IOError:
        pass
