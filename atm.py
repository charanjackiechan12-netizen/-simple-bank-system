balance = 5000
pin = "1234"
def check_pin(entered):
    return entered == pin

def show_menu():
    print("------------------")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("------------------")

def check_balance(balance):
    print(f"Balance: {balance}")

def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    if amount <= balance:
        return balance - amount
    else:
        print(f"Insufficient funds balance is: {balance}")
        return balance
    
entered = input(("Enter PIN: "))

if not check_pin(entered):
    print("Access Denied! Wrong PIN")
else:
    while True:
        show_menu()

        choice = input("Choose (1-4): ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amount = float(input(("Enter your amount to be deposited: ")))
            old_balance = balance
            balance = deposit(balance, amount)
            if balance != old_balance:
                print(f"✓ Deposited Rs.{amount}. New balance: Rs.{balance}")
        elif choice == "3":
            amount = float(input((f"Enter the amount you want to withdraw: ")))
            old_balance = balance
            balance = withdraw(balance, amount)
            if balance != old_balance:    
                print(f"✓ Withdrawal Rs.{amount}. New balance: Rs.{balance}")
        elif choice == "4":
            print("Goodbye Thank You!")
            break
        else:
            print("Invalid Choice")