from helper import print_isequals, new_line
import os
from pathlib import Path


class GuardianX:
    def __init__(self):
        self.file_types = {
            "Documents": [".pdf", ".docx", ".txt", ".pptx"],
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Videos": [".mp4", ".avi", ".mov", ".mkv", ".webm"],
            "Audio": [".mp3", ".wav"],
            "Archives": [".zip", ".rar", ".tar"],
        }

    def get_folder_path(self):
        folder_path = input("Enter complete folder path: ")
        new_line()
        if not folder_path:
            print("No folder path provided. Please try again.")
            return
        if not os.path.exists(folder_path):
            print("The provided folder path does not exist. Please try again.")
            return
        return folder_path

    def show_menu(self):
        print_isequals("GuardianX v1.0 - Personal Digital Assistant")
        menu_options = ["Scan Folder", "Folder Statistics", "About", "Exit"]
        print("Menu Options:")
        for index, options in enumerate(menu_options, start=1):
            print(f"{index}. {options}")

    def get_total_files(self, folder_path):
        total_files = sum(1 for file in Path(folder_path).iterdir() if file.is_file())
        return total_files

    def get_file_type_count(self, folder_path):
        data_type_count = {
            "Documents": 0,
            "Archives": 0,
            "Images": 0,
            "Videos": 0,
            "Others": 0,
        }
        for file in Path(folder_path).rglob("*"):
            if any(
                part.startswith(".") or part.startswith("__") for part in file.parts
            ):
                continue
            if not file.is_file():
                continue
            extension = file.suffix.lower()
            matched = False
            for key, values in self.file_types.items():
                if extension in values:
                    data_type_count[key] += 1
                    matched = True
                    break
                else:
                    data_type_count["Others"] += 1

        return data_type_count

    def folder_statistics(self, folder_path):
        file_type_count = self.get_file_type_count(folder_path=folder_path)
        for category, count in file_type_count.items():
            print(f"{category} : {count}")
        new_line()
        total_files = self.get_total_files(folder_path=folder_path)
        print(f"Total files : {total_files}")

    def scan_folder(self):
        folder_path = self.get_folder_path()
        if not folder_path:
            return
        print("Scan Complete!")
        print(f"Folder: {folder_path}")
        new_line()
        self.folder_statistics(folder_path=folder_path)

    def main(self):
        self.show_menu()
        new_line()
        self.scan_folder()


if __name__ == "__main__":
    app = GuardianX()
    app.main()
