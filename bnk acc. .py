class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self):
        try: # for preventing it from value error
            amt = float(input("Enter amount to deposit: "))
            if amt > 0:
                self.balance = self.balance + amt
                print("Deposit Successful")
            else:
                print("Amount must be positive")
        except ValueError:
            print("Invalid amount!\n"
                  "Please enter numbers only.")

    def withdraw(self):
        try:
            amt = float(input("Enter amount to withdraw: "))
            if amt <= self.balance and amt > 0:
                self.balance -= amt
                print("Withdraw Successful")
            elif amt <= 0:
                print("Amount must be positive")
            else:
                print("Insufficient Balance")
        except ValueError:
            print("Invalid amount! Please enter numbers only.")

    def show_balance(self):
        print("Name :", self.name)
        print("Balance :", self.balance)



while True: # for getting correct value
    name = input("Enter Your Name: ").strip()
    if name.isalpha(): # for checking the string are in letters
        break
    else:
        print("Name should contain only letters!")


while True:
    try:
        balance = float(input("Enter Opening Balance: "))
        if balance >= 0:
            break
        else:
            print("Balance cannot be negative!")
    except ValueError:
        print("Please enter numbers only!")

acc = BankAccount(name, balance)

# For Main Menu

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc.deposit()
    elif choice == "2":
        acc.withdraw()
    elif choice == "3":
        acc.show_balance()
    elif choice == "4":
        print("Thank You")
        break
    else:
        print("Invalid Choice")