import os
import shutil

# Step 1: Define folder paths
source_folder = "images"
destination_folder = "organized_images"

# Step 2: Check source folder
if not os.path.exists(source_folder):
    print("Source folder does not exist!")

else:

    # Step 3: Create destination folder
    os.makedirs(destination_folder, exist_ok=True)

    # Step 4: Get all files
    files = os.listdir(source_folder)

    moved_count = 0

    # Step 5: Process each file
    for file in files:

        source_path = os.path.join(source_folder, file)

        # Check whether it is a file
        if os.path.isfile(source_path):

            # Check JPG extension
            if file.lower().endswith(".jpg"):

                destination_path = os.path.join(
                    destination_folder, file
                )

                # Move the file
                shutil.move(source_path, destination_path)

                print(f"Moved: {file}")

                moved_count += 1

    # Step 6: Display summary
    print("\n========== SUMMARY ==========")
    print("Total JPG files moved:", moved_count)
    print("File organization completed!")