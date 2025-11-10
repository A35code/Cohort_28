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
print(loves[0:4])
print(f"{loves[0:3] =}")
print(f"{loves[0 : 4 : 2] =}")

slice1 : slice = slice(0, 4)
print(f"{loves[slice1] =}")
slice1 = slice(0, 3)
print(f"{loves[slice1] =}")
slice1 = slice(0, 4, 2)
print(f"{loves[slice1] =}")

slice_copy = slice(None, None)
loves_copy = loves[:]
new_loves = loves[slice_copy]
print(f"{loves =} \n {id(loves) =}")
print(f"{new_loves =} \n {id(new_loves) =}")
print(f"{loves_copy =} \n {id(loves_copy) =}")