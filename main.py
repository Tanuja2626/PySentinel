
import os
import sys
import json
import csv
import time
from datetime import datetime

from config import load_config
from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck,
    WebsiteCheck
)
from alerts import AlertManager
from dashboard import generate_dashboard, open_dashboard


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HISTORY_FILE = os.path.join(BASE_DIR, "history.json")
CSV_FILE = os.path.join(BASE_DIR, "uptime.csv")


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


def save_website_csv(results):

    file_exists = os.path.exists(CSV_FILE)

    write_header = (
        not file_exists or os.path.getsize(CSV_FILE) == 0
    )

    with open(CSV_FILE, "a", newline="") as file:

        fields = [
            "time",
            "url",
            "status_code",
            "response_ms",
            "status"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        if write_header:
            writer.writeheader()

        for result in results:

            writer.writerow({
                "time": datetime.now().isoformat(),
                "url": result["url"],
                "status_code": result["status_code"],
                "response_ms": result["response_ms"],
                "status": result["status"]
            })


def website_report():

    if not os.path.exists(CSV_FILE):
        print("No website history found.")
        return

    sites = {}

    with open(CSV_FILE, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            url = row["url"]

            if url not in sites:
                sites[url] = {
                    "total": 0,
                    "up": 0,
                    "response_times": []
                }

            sites[url]["total"] += 1

            if row["status"] in ("OK", "WARN"):
                sites[url]["up"] += 1

            try:
                response = float(row["response_ms"])
                sites[url]["response_times"].append(response)
            except (ValueError, TypeError):
                pass

    print("\n===== Website Uptime Report =====")

    for url, data in sites.items():

        total = data["total"]
        up = data["up"]

        percentage = (up / total) * 100

        times = data["response_times"]

        average = sum(times) / len(times) if times else 0

        print(f"\nWebsite: {url}")
        print(f"Total Checks: {total}")
        print(f"Successful Checks: {up}")
        print(f"Uptime: {percentage:.2f}%")
        print(f"Average Response: {average:.2f} ms")


def run_checks():

    config = load_config()

    results = []
    website_results = []

    # System Monitoring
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
            results.append(check.run())

    # Website Monitoring
    for url in config["sites"]:

        check = WebsiteCheck(url, timeout=5)

        result = check.run()

        # Unique name for each website alert
        result["name"] = f"Website ({url})"

        website_results.append(result)
        results.append(result)

    return results, website_results


def display_results(results):

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    print("\n===== PySentinel System & Website Monitor =====")

    for result in results:

        status = result["status"]
        color = colors.get(status, "")

        print(
            f"{color}[{status}]\033[0m "
            f"{result['name']}: {result['detail']}"
        )

        if "response_ms" in result:
            print(
                f"  Response Time: {result['response_ms']} ms"
            )


def main():

    os.system("")

    args = sys.argv[1:]

    if "--summary" in args:
        show_summary()
        return

    if "--website-report" in args:
        website_report()
        return

    # WATCH MODE
    if args and args[0] == "watch":

        every = 60

        if "--every" in args:

            try:
                index = args.index("--every")
                every = int(args[index + 1])
            except (ValueError, IndexError):
                print("Usage: python main.py watch --every 60")
                return

        if every < 1:
            print("Interval must be at least 1 second.")
            return

        alert_manager = AlertManager(threshold=2)

        print("\n===== PySentinel WATCH MODE =====")
        print(f"Monitoring interval: {every} seconds")
        print("Press Ctrl+C to stop monitoring.\n")

        round_number = 0
        browser_opened = False

        try:

            while True:

                round_number += 1

                print(f"\n========== ROUND {round_number} ==========")

                results, website_results = run_checks()

                display_results(results)

                # Process alerts
                for result in results:
                    alert_manager.process(result)

                # Save history and website results
                save_history(results)
                save_website_csv(website_results)

                # Generate HTML dashboard
                generate_dashboard(results)

                # Open browser only once
                if not browser_opened:
                    open_dashboard()
                    browser_opened = True

                print("\nHistory saved successfully!")
                print("Dashboard updated successfully!")

                print(f"\nNext check in {every} seconds...")

                time.sleep(every)

        except KeyboardInterrupt:

            print("\n\nMonitoring stopped by user.")
            print(f"Total rounds completed: {round_number}")
            print("Thank you for using PySentinel!")

        return

    # NORMAL MODE
    results, website_results = run_checks()

    display_results(results)

    save_history(results)
    save_website_csv(website_results)

    print("\nHistory saved successfully!")
    print("Website results saved to uptime.csv!")


if __name__ == "__main__":
    main()
