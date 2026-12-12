
import os
import shutil
from datetime import datetime


# 1. Disk Usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return (
        total / (1024 ** 3),
        used / (1024 ** 3),
        free / (1024 ** 3)
    )


# 2. Folder Size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                total_size += os.path.getsize(filepath)
            except (OSError, PermissionError):
                continue

    return total_size


# 3. Find Largest Files
def largest_files(path, n=5):
    file_list = []

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                size = os.path.getsize(filepath)
                file_list.append((size, filepath))
            except (OSError, PermissionError):
                continue

    return sorted(file_list, reverse=True)[:n]


# 4. Count File Extensions
def count_extensions(path):
    extensions = {}

    for root, dirs, files in os.walk(path):
        for file in files:
            extension = os.path.splitext(file)[1].lower()

            if extension:
                extensions[extension] = extensions.get(extension, 0) + 1

    return extensions


# 5. Convert Bytes into readable format
def human_size(size):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"


# 6. Main Function
def main():

    print("\n===== PySentinel System Health Report =====")

    path = input(
        "Enter folder path (Press Enter for current folder): "
    ).strip()

    if not path:
        path = os.getcwd()

    if not os.path.isdir(path):
        print("Error: Folder does not exist!")
        return

    total, used, free = disk_usage("D:\\")

    folder = folder_size(path)

    biggest = largest_files(path, 5)

    extensions = count_extensions(path)

    timestamp = datetime.now()

    print("\nDate & Time:", timestamp)

    print("\n--- Disk Information ---")
    print(f"Total Space: {total:.2f} GB")
    print(f"Used Space: {used:.2f} GB")
    print(f"Free Space: {free:.2f} GB")

    free_percent = (free / total) * 100 if total else 0

    print("\n--- Folder Information ---")
    print("Folder:", path)
    print("Folder Size:", human_size(folder))

    print("\n--- Top 5 Largest Files ---")

    for size, filepath in biggest:
        print(human_size(size), "-", filepath)

    print("\n--- File Extensions Report ---")

    for ext, count in sorted(extensions.items()):
        print(f"{ext} : {count} files")

    # Save report in log file
    with open("health_log.txt", "a") as log:
        log.write(
            f"{timestamp} | Free Disk: {free_percent:.2f}% "
            f"| Folder Size: {human_size(folder)}\n"
        )

    print("\nHealth report saved successfully!")
    print("Report Location:", os.path.abspath("health_log.txt"))


if __name__ == "__main__":
    main()
