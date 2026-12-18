import requests
import time
import json
from datetime import datetime


def check_website(url):
    try:
        start_time = time.time()

        response = requests.get(url, timeout=10)

        end_time = time.time()
        response_time = end_time - start_time

        return {
            "url": url,
            "status": response.status_code,
            "response_time": round(response_time, 3),
            "error": None
        }

    except requests.exceptions.Timeout:
        return {
            "url": url,
            "status": None,
            "response_time": None,
            "error": "Request Timeout"
        }

    except requests.exceptions.RequestException as error:
        return {
            "url": url,
            "status": None,
            "response_time": None,
            "error": str(error)
        }
        


def show_summary(results):
    print("\n===== Website Summary Report =====")

    total = len(results)

    up = sum(
        1 for r in results
        if r["status"] is not None
        and 200 <= r["status"] < 400
    )

    failed = total - up

    print("Total Websites:", total)
    print("Websites UP:", up)
    print("Websites with Issues:", failed)
    


def save_history(results):
    history = {
        "checked_at": datetime.now().isoformat(),
        "results": results
    }

    try:
        with open("website_history.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []

    data.append(history)

    with open("website_history.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\nHistory saved successfully!")


        
if __name__ == "__main__":

    websites = [
        "https://www.google.com",
        "https://www.github.com",
        "https://www.wikipedia.org"
    ]

    print("\n===== Website Uptime Monitor =====")

    results = []

    for url in websites:
        result = check_website(url)
        results.append(result)

        print("\nWebsite:", result["url"])

        if result["error"]:
            print("Result: ERROR")
            print("Error:", result["error"])

        elif 200 <= result["status"] < 400:
            print("Result: UP")
            print("Status:", result["status"])

        else:
            print("Result: HTTP ERROR")
            print("Status:", result["status"])

        print("Response Time:", result["response_time"])

    show_summary(results)
    save_history(results)
