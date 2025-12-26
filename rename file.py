import os
import re

def fix_uppercase_images():
    folder_path = input("📁 Folder path: ").strip()

    if not os.path.isdir(folder_path):
        print("❌ Invalid folder path!")
        return

    files = os.listdir(folder_path)

    # Regex: IMAGE + digits + extension
    pattern = re.compile(r"^IMAGE(\d+)(\.[a-zA-Z0-9]+)$")

    for filename in files:
        old_path = os.path.join(folder_path, filename)

        if os.path.isfile(old_path):
            match = pattern.match(filename)
            if match:
                new_filename = f"image{match.group(1)}{match.group(2).lower()}"
                new_path = os.path.join(folder_path, new_filename)

                if filename != new_filename:
                    os.rename(old_path, new_path)
                    print(f"🔄 {filename} → {new_filename}")
                else:
                    print(f"✔️ {filename} (already correct)")

    print("\n🎉 All IMAGE→image rename completed!")

fix_uppercase_images()
