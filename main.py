from helper import print_isequals, give_tab_space, new_line
class GuardianX:
    def __init__(self):
        pass

    def show_menu(self):
        print_isequals(f"{give_tab_space(3)}GuardianX v1.0\n{give_tab_space(2)}Personal Digital Assistant")
        menu_options = ["Scan Folder","Folder Statistics","About","Exit"]
        for index, options in enumerate(menu_options, start=1):
            print(f"{give_tab_space(1)}{index}. {options}")

    def main(self):
        self.show_menu()
        new_line()

if __name__ == "__main__":
    app = GuardianX()
    app.main()