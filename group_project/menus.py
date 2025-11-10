from typing import List, Dict

def menu(prompt: str, options: List[str]) -> int:
    """Display a menu and return valid numeric choice."""
    while True:
        print("\n" + prompt)
        for i, opt in enumerate(options, start=1):
            print(f"{i}. {opt}")
        try:
            choice = int(input("Enter choice: "))
            if 1 <= choice <= len(options):
                return choice
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Invalid input. Enter a number.")

def display_results(results: List[Dict], config: dict) -> None:
    """Paginated results display."""
    size = config["display_size"]
    total = len(results)
    page = 0

    while True:
        start = page * size
        end = start + size
        page_results = results[start:end]

        print(f"\nShowing results {start+1}–{min(end, total)} of {total}\n")
        for item in page_results:
            print(f"{'[DIR]' if item['is_directory'] else '[FILE]'} {item['path']}")
            print(f"   Created: {item['created']} | Modified: {item['modified']}")

        options = []
        if start > 0:
            options.append("Previous Page")
        if end < total:
            options.append("Next Page")
        options.append("Return to Main Menu")

        choice = menu("Navigation:", options)

        if options[choice - 1] == "Previous Page":
            page -= 1
        elif options[choice - 1] == "Next Page":
            page += 1
        else:
            break
