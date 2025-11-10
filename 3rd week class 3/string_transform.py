statement: str = " Emmanuel goes to school "
print(f"{statement.lower() =}")
print(f"{statement.upper() =}")
print(f"{statement.title() =}")
print(f"{statement.capitalize() =}")

ending: str = "Emmanuel dates Rita"
reality: str = ending.replace("Emmanuel", "Peter")
print(f"{reality =}")

loves: list[str] = [
    "Cyntia", #0
    "Juliet", #1
    "Maryam", #2
    "Fatima", #3
    "Salma", #4
    "Rita", #5
    "Loveth",#6
    "Lizzy", #7
    "Aisha", #8
    "Hope", #9
    "Gift", #10
]

printout: str = ", ".join(loves)
print(f"Anderw is friends with {printout}")

print(f"{statement.removeprefix(' E') =}")
print(f"{statement.removesuffix(' ') =}")
print(f"{statement.strip(' ') =}")
print(f"{statement.replace(' ','') =}")