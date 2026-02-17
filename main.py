import os
import shutil

# Configuration: Directory to organize
# Ideally, this would be an argument passed via command line, 
# but hardcoding it is fine for a simple script.
TARGET_DIR = "Downloads_To_Sort"

# Mapping extensions to folder names
EXTENSION_MAP = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".mp4": "Media",
    ".mp3": "Media",
    ".zip": "Archives",
    ".rar": "Archives"
}

def organize_files():
    """
    Scans the target directory and moves files into subfolders 
    based on their extensions.
    """
    # Check if directory exists to avoid crashing
    if not os.path.exists(TARGET_DIR):
        print(f"Error: The directory '{TARGET_DIR}' does not exist.")
        print("Please create it and add some files to test.")
        return

    print(f"Starting cleanup of: {TARGET_DIR}...")
    moved_count = 0

    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR, filename)

        # Skip directories to avoid recursive mess
        if os.path.isdir(file_path):
            continue

        # Get extension (lowercase to handle .JPG vs .jpg)
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        if ext in EXTENSION_MAP:
            folder_name = EXTENSION_MAP[ext]
            destination_path = os.path.join(TARGET_DIR, folder_name)

            # Create destination folder if needed
            if not os.path.exists(destination_path):
                os.makedirs(destination_path)
            
            # Move file
            try:
                shutil.move(file_path, os.path.join(destination_path, filename))
                print(f"Moved: {filename} -> {folder_name}/")
                moved_count += 1
            except Exception as e:
                print(f"Error moving {filename}: {e}")

    print(f"Done! Total files organized: {moved_count}")

if __name__ == "__main__":
    organize_files()