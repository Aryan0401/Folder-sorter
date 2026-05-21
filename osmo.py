import os
import shutil

# Current directory
source_folder = os.getcwd()

# Get all files
all_files = os.listdir(source_folder)

for file in all_files:

    file_path = os.path.join(source_folder, file)

    # Ignore folders
    if os.path.isfile(file_path):

        # Check if filename contains "_"
        if "_" in file:

            # Get folder name from prefix
            folder_name = file.split("_")[0]

            # Create folder for files in the same category
            folder_path = os.path.join(source_folder, folder_name)
            os.makedirs(folder_path, exist_ok=True)

            # Move file to folders
            shutil.move(file_path,
                        os.path.join(folder_path, file))

            print(f"Moved {file} -> {folder_name}/")

print("Sorting complete!")