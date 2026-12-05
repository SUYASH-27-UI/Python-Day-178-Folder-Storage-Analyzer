import os
import csv
from collections import defaultdict

def analyze_folder(folder_path):
    extension_sizes = defaultdict(int)
    extension_counts = defaultdict(int)
    large_files = []

    total_size = 0
    total_files = 0

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                size = os.path.getsize(file_path)
                extension = os.path.splitext(file)[1].lower()

                if not extension:
                    extension = "No Extension"

                total_size += size
                total_files += 1

                extension_sizes[extension] += size
                extension_counts[extension] += 1

                if size > 10 * 1024 * 1024:
                    large_files.append((file_path, size))

            except OSError:
                print(f"Skipped: {file_path}")

    print("\n========== STORAGE REPORT ==========")
    print(f"Total Files: {total_files}")
    print(f"Total Storage: {total_size / (1024 * 1024):.2f} MB")

    print("\nStorage by File Type:")

    for ext, size in sorted(
        extension_sizes.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(
            f"{ext}: {extension_counts[ext]} files | "
            f"{size / (1024 * 1024):.2f} MB"
        )

    print("\nLarge Files (Above 10 MB):")

    if large_files:
        for path, size in large_files:
            print(f"{path} - {size / (1024 * 1024):.2f} MB")
    else:
        print("No large files found.")

    with open("storage_report.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["File Type", "File Count", "Size (MB)"])

        for ext, size in extension_sizes.items():
            writer.writerow([
                ext,
                extension_counts[ext],
                round(size / (1024 * 1024), 2)
            ])

    print("\nCSV report saved as storage_report.csv")


folder = input("Enter folder path to analyze: ").strip()

if os.path.isdir(folder):
    analyze_folder(folder)
else:
    print("Invalid folder path!")
