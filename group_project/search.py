import os
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict

def run_search(config: dict, query: str) -> List[Dict]:
    """Search for files/folders under root_path that match query."""
    results = []
    start_time = time.time()

    if not config["case_sensitive"]:
        query = query.lower()

    for dirpath, dirnames, filenames in os.walk(config["root_path"]):
        # Check directories
        for d in dirnames:
            match_name = d if config["case_sensitive"] else d.lower()
            if query in match_name:
                results.append(get_item_info(Path(dirpath) / d))

        # Check files
        for f in filenames:
            match_name = f if config["case_sensitive"] else f.lower()
            if query in match_name:
                results.append(get_item_info(Path(dirpath) / f))

    elapsed = time.time() - start_time
    print(f"\nFound {len(results)} matches in {elapsed:.2f} seconds.\n")
    return results

def get_item_info(path: Path) -> Dict:
    """Return dictionary with metadata about a file or folder."""
    stats = path.stat()
    return {
        "path": str(path.resolve()),
        "is_directory": path.is_dir(),
        "created": datetime.fromtimestamp(stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    }
