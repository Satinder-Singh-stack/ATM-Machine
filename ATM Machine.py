# 🔐 PIN System
correct_pin = "1234"
entered_pin = input("Enter your PIN: ")

if entered_pin != correct_pin:
    print("Wrong PIN! Access denied.")
    exit()


def show_balance(balance):
    print(f"\nYour balance is ₹{balance:.2f}\n")


def deposit():
    try:
        amount = float(input("Enter amount to deposit: "))
    except:
        print("Invalid input!\n")
        return 0

    if amount < 0:
        print("Amount must be greater than 0\n")
        return 0
    else:
        return amount


def withdraw(balance):
    try:
        amount = float(input("Enter amount to withdraw: "))
    except:
        print("Invalid input!\n")
        return 0

    # 🔴 Withdrawal limit
    if amount > 50000:
        print("Withdrawal limit exceeded (Max ₹5000)\n")
        return 0

    if amount > balance:
        print("Insufficient funds\n")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0\n")
        return 0
    else:
        return amount


def main():
    # 💾 Load balance from file
    try:
        with open("balance.txt", "r") as file:
            balance = float(file.read())
    except:
        balance = 0

    transactions = []
    is_running = True

    while is_running:
        print("\n" + "="*20)
        print("   BANKING PROGRAM")
        print("="*20)
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")
        print("="*20)

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            show_balance(balance)

        elif choice == '2':
            amount = deposit()
            balance += amount
            if amount > 0:
                transactions.append(f"Deposited: ₹{amount}")
            print()

        elif choice == '3':
            amount = withdraw(balance)
            balance -= amount
            if amount > 0:
                transactions.append(f"Withdrawn: ₹{amount}")
            print()

        elif choice == '4':
            print("\n--- Transaction History ---")
            if transactions:
                for t in transactions:
                    print(t)
            else:
                print("No transactions yet.")
            print()

        elif choice == '5':
            is_running = False

        else:
            print("Invalid choice!\n")

    # 💾 Save balance to file
    with open("balance.txt", "w") as file:
        file.write(str(balance))

    print(f"\nFinal balance: ₹{balance:.2f}")
    print("Thank you! Have a nice day!")


if __name__ == '__main__':
    main()