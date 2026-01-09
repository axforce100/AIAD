from pathlib import Path
import yaml


def load_config():
    """
    Load YAML configuration and resolve paths.
    """
    project_root = Path(__file__).resolve().parents[1]
    config_path = project_root / "config" / "config.yaml"

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    # Resolve paths relative to project root
    config["paths"]["project_root"] = project_root
    config["paths"]["data"] = project_root / config["paths"]["data"]
    config["outputs"]["model"] = project_root / config["outputs"]["model"]
    config["outputs"]["metrics"] = project_root / config["outputs"]["metrics"]

    return config
