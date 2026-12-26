
import os
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ALERT_FILE = os.path.join(BASE_DIR, "alerts.log")


class AlertManager:

    def __init__(self, threshold=2):
        self.threshold = threshold
        self.failure_counts = {}
        self.alerted = set()

    def process(self, result):

        name = result["name"]
        status = result["status"]

        if status == "FAIL":

            self.failure_counts[name] = (
                self.failure_counts.get(name, 0) + 1
            )

            if (
                self.failure_counts[name] >= self.threshold
                and name not in self.alerted
            ):
                message = f"ALERT: {name} failed {self.failure_counts[name]} times in a row."
                self.log(message)
                self.alerted.add(name)

        else:

            self.failure_counts[name] = 0

            if name in self.alerted:
                message = f"RECOVERED: {name} is working again."
                self.log(message)
                self.alerted.remove(name)

    def log(self, message):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        full_message = f"[{timestamp}] {message}"

        print(full_message)

        with open(ALERT_FILE, "a", encoding="utf-8") as file:
            file.write(full_message + "\n")
