age_str: str = input("Enter your age: ")

age: int = int(age_str)

#IF STATEMENT
if age >= 18 :
    print("You are of age")
else:
    print("You are underage")


print("this is the end")

#Mistake 1: using non bool type data as 'if' conditions
if age:
    print("you are of age")

#Mistake 2:leaving the 'if' branch empty
if age >= 18:
    pass
else: 
    print("you are underage")

#leaving the else branch empty
if age >= 18:
    print("you are okay")
else:
    pass

print("the end")