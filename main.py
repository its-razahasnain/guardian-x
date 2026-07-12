from helper import print_isequals, new_line
import os


class GuardianX:
    def __init__(self):
        pass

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

    def getting_total_files(self, folder_path):
        total_files = 0
        for root, directory, files in os.walk(folder_path):
            total_files += len(files)
        return total_files

    def scan_folder(self):
        folder_path = self.get_folder_path()
        if not folder_path:
            return
        print("Scan Complete!")
        print(f"Folder: {folder_path}")
        new_line()
        total_files = self.getting_total_files(folder_path)
        print(f"Total Items: {total_files}")

    def main(self):
        self.show_menu()
        new_line()
        self.scan_folder()


if __name__ == "__main__":
    app = GuardianX()
    app.main()
