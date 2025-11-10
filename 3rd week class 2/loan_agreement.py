print("**** Welcome to Emmanuel's loan service ****\nProvide the following and we can get started")
print("Note any mistake or wrong input will cause you to resart the sequence")
surname = input("Surname: ")
firstname = input("First name: ")
print("Please choose a bank\n1. Access bank\n2. Zenith bank\n3. Union bank\n4. Fidelity bank\n5. UBA bank\n6. First bank\nJust type bank name")
bank_name = str(input("Please select a bank: ")).upper()
if bank_name == "ACCESS":
    rate_of_loan = 5
elif bank_name == "ZENITH":
    rate_of_loan = 15
elif bank_name == "UNION":
    rate_of_loan = 3
elif bank_name == "FIDELITY":
    rate_of_loan = 10
elif bank_name == "UBA":
    rate_of_loan = 7
elif bank_name == "FIRST":
    rate_of_loan = 12
else:
    rate_of_loan = 8
amount_loaned = int(input("Amount loaned in Naira: "))
years_of_loan = int(input("Time of the loan in years: "))

interest = (amount_loaned * rate_of_loan * years_of_loan) / 100

message = f"""Dear {firstname} {surname} you have made a request to loan {amount_loaned} naira at the rate of {rate_of_loan}% within the span of {years_of_loan} years"""

print(message)

total_amount_returning = interest + amount_loaned

print("Do you wish to continue")
option = input("Yes or No (typing no means you have cancelled the request): ").lower()
if option == "yes":
    message2 = f"""✅Your request was successful \nThe total amount to be paid after {years_of_loan} years is {total_amount_returning} Naira \nThank you for choosing {bank_name} bank and have a nice day🤝 """
    print(message2)
elif option == "no":
    print("❌You have successfully cancelled the request")
    print("Take care and have a nice day👋")
else:
    print("For typing wrong input you will have to start the process again")