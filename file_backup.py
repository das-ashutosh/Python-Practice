import shutil
import os
from datetime import datetime

source = input("Enter source file path: ")

if os.path.isfile(source):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = source + "." + timestamp + ".bak"

    shutil.copy2(source, backup)

    print("Backup created successfully!")
    print("Backup file:", backup)
else:
    print("Source file does not exist")
