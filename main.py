
import os
import sys
import json
from datetime import datetime

from config import load_config
from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")


def show_summary():
    try:
        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    counts = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]
            counts.setdefault(name, 0)

            if result["status"] == "FAIL":
                counts[name] += 1

    print("\n===== PySentinel Failure Summary =====")

    for name, count in counts.items():
        print(f"{name}: {count} failures")


def save_history(results):
    try:
        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append({
        "time": datetime.now().isoformat(),
        "results": results
    })

    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def main():

    os.system("")

    if "--summary" in sys.argv:
        show_summary()
        return

    config = load_config()
    results = []

    for folder in config["watch_folders"]:

        checks = [
            DiskSpaceCheck(
                folder,
                config["min_free_percent"]
            ),

            FolderSizeCheck(
                folder,
                config["max_folder_mb"]
            ),

            LargeFileCheck(
                folder,
                config["large_file_mb"]
            )
        ]

        for check in checks:
            result = check.run()
            results.append(result)

    print("\n===== PySentinel System Monitor =====")

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    for result in results:
        status = result["status"]
        color = colors[status]

        print(
            f"{color}[{status}]\033[0m "
            f"{result['name']}: {result['detail']}"
        )

    save_history(results)

    print("\nHistory saved successfully!")


if __name__ == "__main__":
    main()
