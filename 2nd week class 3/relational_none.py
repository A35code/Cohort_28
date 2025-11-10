age: int | None = None

print(f"{age == None =}")
print(f"{age != None =}")

print(f"{age is None = }")
print(f"{age is not None = }")

pointer_age = id(age)
pointer_none = id(None)
print(f"{pointer_age == pointer_none = }")

num = ["I am sorry"]
item = ["I am sorry"]
pointer_num = id(num)
pointer_item = id(item)