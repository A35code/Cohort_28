from config import init_config, set_root_path, toggle_case, set_display_size
from search import run_search
from menus import menu, display_results

def main() -> None:
    config = init_config()

    while True:
        choice = menu("Main Menu", [
            "Search for a File/Folder",
            "View Current Settings",
            "Edit Settings",
            "Exit"
        ])

        if choice == 1:  # Search
            query = input("Enter search term: ")
            results = run_search(config, query)
            if len(results) > 0:
                display_results(results, config)
            else:
                print("No results found.")

        elif choice == 2:  # View settings
            print("\nCurrent Settings:")
            for k, v in config.items():
                print(f" {k}: {v}")

        elif choice == 3:  # Edit settings
            sub_choice = menu("Edit Settings", [
                "Change Root Path",
                "Toggle Case Sensitivity",
                "Change Display Size",
                "Back to Main Menu"
            ])
            if sub_choice == 1:
                new_path = input("Enter new root path: ")
                if set_root_path(config, new_path):
                    print("Root path updated.")
                else:
                    print("Invalid path.")
            elif sub_choice == 2:
                toggle_case(config)
                print(f"Case sensitivity set to {config['case_sensitive']}.")
            elif sub_choice == 3:
                try:
                    size = int(input("Enter display size (3–20): "))
                    if set_display_size(config, size):
                        print("Display size updated.")
                    else:
                        print("Invalid size.")
                except ValueError:
                    print("Invalid input.")

        elif choice == 4:  # Exit
            print("Exiting File-Finder. Goodbye!👋")
            break

if __name__ == "__main__":
    main()
