OPERATIONS = [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division",
    "Floor division",
    "Modulus",
    "Logarithm",
    "Exponent",
    "Power",
    "Root",
]

def print_menu() -> None:
    print("Welcome to the calculator.")
    print("Select an operation from the following")
    #range takes (start, stop, step)
    #range(start, stop) step = 1
    #range(stop) start = 0, step = 1
    for i in range(10):
        num: int = i + 1
        operation = OPERATIONS[i]
        print(f"{num}. {operation}")
    print()
    
#if __name__ == "__main__":
#    print_menu()
print_menu()