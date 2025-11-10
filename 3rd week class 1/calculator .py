def operations():
    print("Thank you for choosing Emmanuel's calculator")
    print("\n PLEASE SELECT AN OPERATION")
    print("Choose 1 to add \nchoose 2 to subtract \nChoose 3 for multiplication \nChoose 4 for subtraction")

operations()

option = input("pick one: ")
if option == '1' :
    num1  = float(input("enter number: "))
    num2  = float(input("enter number: "))
    ans = num1 + num2
    print(ans)
elif option == '2' :
    num1  = float(input("enter number: "))
    num2  = float(input("enter number: "))
    ans = num1 - num2
    print(ans)
elif option == '3' :
    num1  = float(input("enter number: "))
    num2  = float(input("enter number: "))
    ans = num1 * num2
    print(ans)
elif option == '4' :
    num1  = float(input("enter number: "))
    num2  = float(input("enter number: "))
    if num2 == 0:
        print("you must choose a positive number other than 0")
    else:
        ans = num1 / num2
        print(ans)
elif option == '5' :
    num1  = float(input("enter number: "))
    num2  = float(input("enter number: "))
    ans = num1 ** num2
    print(ans)
else:
    print("choose a viable option from the above given")



