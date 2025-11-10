from pathlib import Path

# Default configuration
def init_config() -> dict:
    """Initialize the configuration dictionary with default values."""
    return {
        "root_path": str(Path.home()),
        "case_sensitive": True,
        "display_size": 10
    }

def set_root_path(config: dict, new_path: str) -> bool:
    """Update root_path if valid directory, return success."""
    path = Path(new_path)
    if path.exists() and path.is_dir():
        config["root_path"] = str(path)
        return True
    return False

def toggle_case(config: dict) -> None:
    """Toggle case sensitivity setting."""
    config["case_sensitive"] = not config["case_sensitive"]

def set_display_size(config: dict, size: int) -> bool:
    """Set display size between 3 and 20."""
    if 3 <= size <= 20:
        config["display_size"] = size
        return True
    return False
