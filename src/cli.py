from .services import Bank
from .models import SavingsAccount, CurrentAccount


def menu():

    bank = Bank()

    while True:

        print("\n==== BANK MENU ====")
        print("1. Open Savings Account")
        print("2. Open Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. Show Statement")
        print("7. Exit")

        choice = input("Enter choice: ")

        try:

            if choice == "1":

                acc_id = input("Account ID: ")
                owner = input("Owner: ")

                bank.open_account(SavingsAccount(acc_id, owner))
                print("Savings Account Created.")

            elif choice == "2":

                acc_id = input("Account ID: ")
                owner = input("Owner: ")
                limit = float(input("Overdraft Limit: "))

                bank.open_account(CurrentAccount(acc_id, owner, limit))
                print("Current Account Created.")

            elif choice == "3":

                acc_id = input("Account ID: ")
                amount = float(input("Amount: "))

                bank.get_account(acc_id).deposit(amount)

                print("Deposit successful.")

            elif choice == "4":

                acc_id = input("Account ID: ")
                amount = float(input("Amount: "))

                bank.get_account(acc_id).withdraw(amount)

                print("Withdraw successful.")

            elif choice == "5":

                from_id = input("From Account: ")
                to_id = input("To Account: ")
                amount = float(input("Amount: "))

                bank.transfer(from_id, to_id, amount)

                print("Transfer successful.")

            elif choice == "6":

                acc_id = input("Account ID: ")
                acc = bank.get_account(acc_id)

                for txn in acc.statement():
                    print(txn)

                print("Balance:", acc.get_balance())

            elif choice == "7":

                break

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()