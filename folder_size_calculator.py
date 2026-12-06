import os

folder = input("Enter folder path: ")

if not os.path.isdir(folder):
    print("Folder not found")
else:
    total_size = 0
    file_count = 0

    for root, dirs, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)

            try:
                total_size += os.path.getsize(path)
                file_count += 1
            except OSError:
                pass

    size_mb = total_size / (1024 * 1024)

    print("Total files:", file_count)
    print("Folder size:", round(size_mb, 2), "MB")
