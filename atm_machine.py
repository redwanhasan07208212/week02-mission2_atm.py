initial_amount = 25000 
user_pin = 1234

while True:
    print("Welcome to the ATM Machine")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")

    choice = input("Please select an option (1-4): ")

    if choice == '1':
        pin = int(input("Enter your PIN: "))
        if pin == user_pin:
            print(f"Your current balance is: ${initial_amount}")
        else:
            print("Incorrect PIN. Please try again.")

    elif choice == '2':
        pin = int(input("Enter your PIN: "))
        if pin == user_pin:
            amount = float(input("Enter the amount to withdraw: "))
            if amount <= initial_amount:
                initial_amount -= amount
                print(f"You have withdrawn ${amount}. Your new balance is: ${initial_amount}")
            else:
                print("Insufficient funds.")
        else:
            print("Incorrect PIN. Please try again.")

    elif choice == '3':
        pin = int(input("Enter your PIN: "))
        if pin == user_pin:
            amount = float(input("Enter the amount to deposit: "))
            initial_amount += amount
            print(f"You have deposited ${amount}. Your new balance is: ${initial_amount}")
        else:
            print("Incorrect PIN. Please try again.")

    elif choice == '4':
        print("Thank you for using the ATM Machine. Goodbye!")
        break

    else:
        print("Invalid option selected. Please try again.")