import os

folder_path = r"C:\Users\User\OneDrive\Desktop\python\movie_booking_system"

for root, dirs, files in os.walk(folder_path):
    print("\n📁 Folder:", root)

    for file in files:
        print("   📄", file)