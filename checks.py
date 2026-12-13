
import os
import shutil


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
