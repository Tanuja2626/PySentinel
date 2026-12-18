
import os
import shutil
import requests
import time


# 1. Base Class
class Check:

    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError


# 2. Disk Space Check
class DiskSpaceCheck(Check):

    def __init__(self, path, minimum):
        super().__init__("Disk Space")
        self.path = path
        self.minimum = minimum

    def run(self):
        try:
            total, used, free = shutil.disk_usage(self.path)

            free_percent = (free / total) * 100

            if free_percent < self.minimum / 2:
                status = "FAIL"
            elif free_percent < self.minimum:
                status = "WARN"
            else:
                status = "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Free space: {free_percent:.2f}%"
            }

        except OSError as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }


# 3. Folder Size Check
class FolderSizeCheck(Check):

    def __init__(self, folder, maximum):
        super().__init__("Folder Size")
        self.folder = folder
        self.maximum = maximum

    def run(self):
        size = 0

        if not os.path.isdir(self.folder):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)

                try:
                    size += os.path.getsize(path)
                except OSError:
                    pass

        size_mb = size / (1024 * 1024)

        if size_mb > self.maximum * 2:
            status = "FAIL"
        elif size_mb > self.maximum:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }


# 4. Large File Check
class LargeFileCheck(Check):

    def __init__(self, folder, maximum):
        super().__init__("Large File")
        self.folder = folder
        self.maximum = maximum

    def run(self):
        largest = 0

        if not os.path.isdir(self.folder):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)

                try:
                    size = os.path.getsize(path)
                    largest = max(largest, size)
                except OSError:
                    pass

        size_mb = largest / (1024 * 1024)

        if size_mb > self.maximum * 2:
            status = "FAIL"
        elif size_mb > self.maximum:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Largest file: {size_mb:.2f} MB"
        }
# 5. Website Uptime Check
class WebsiteCheck(Check):

    def __init__(self, url, timeout=5):
        super().__init__("Website")
        self.url = url
        self.timeout = timeout

    def run(self):
        start = time.perf_counter()

        try:
            response = requests.get(
                self.url,
                timeout=self.timeout
            )

            response_ms = (time.perf_counter() - start) * 1000

            if 200 <= response.status_code < 300:
                status = "OK"
                detail = "Website is reachable"
            else:
                status = "FAIL"
                detail = f"HTTP error: {response.status_code}"

            return {
                "name": self.name,
                "url": self.url,
                "status": status,
                "status_code": response.status_code,
                "response_ms": round(response_ms, 2),
                "detail": detail
            }

        except requests.exceptions.Timeout:
            detail = "Request timed out"

        except requests.exceptions.ConnectionError:
            detail = "Connection failed"

        except requests.exceptions.RequestException as error:
            detail = f"Request error: {error}"

        return {
            "name": self.name,
            "url": self.url,
            "status": "FAIL",
            "status_code": "",
            "response_ms": round(
                (time.perf_counter() - start) * 1000, 2
            ),
            "detail": detail
        }