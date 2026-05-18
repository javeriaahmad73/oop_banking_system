# Import Bank class from services.py
from .services import Bank

# Import account classes from models.py
from .models import SavingsAccount, CurrentAccount


# Function to display and handle the banking menu
def menu():

    # Create a Bank object
    bank = Bank()

    # Infinite loop to keep menu running
    while True:

        # Display menu options
        print("\n==== BANK MENU ====")
        print("1. Open Savings Account")
        print("2. Open Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. Show Statement")
        print("7. Exit")

        # Take user choice
        choice = input("Enter choice: ")

        # Error handling block
        try:

            # Option 1: Create Savings Account
            if choice == "1":

                # Take account information
                acc_id = input("Account ID: ")
                owner = input("Owner: ")

                # Create SavingsAccount object and add to bank
                bank.open_account(SavingsAccount(acc_id, owner))

                print("Savings Account Created.")

            # Option 2: Create Current Account
            elif choice == "2":

                # Take account information
                acc_id = input("Account ID: ")
                owner = input("Owner: ")

                # Take overdraft limit
                limit = float(input("Overdraft Limit: "))

                # Create CurrentAccount object and add to bank
                bank.open_account(CurrentAccount(acc_id, owner, limit))

                print("Current Account Created.")

            # Option 3: Deposit Money
            elif choice == "3":

                # Ask for account ID
                acc_id = input("Account ID: ")

                # Ask for deposit amount
                amount = float(input("Amount: "))

                # Find account and deposit amount
                bank.get_account(acc_id).deposit(amount)

                print("Deposit successful.")

            # Option 4: Withdraw Money
            elif choice == "4":

                # Ask for account ID
                acc_id = input("Account ID: ")

                # Ask for withdraw amount
                amount = float(input("Amount: "))

                # Find account and withdraw amount
                bank.get_account(acc_id).withdraw(amount)

                print("Withdraw successful.")

            # Option 5: Transfer Money
            elif choice == "5":

                # Ask source account
                from_id = input("From Account: ")

                # Ask destination account
                to_id = input("To Account: ")

                # Ask transfer amount
                amount = float(input("Amount: "))

                # Perform transfer
                bank.transfer(from_id, to_id, amount)

                print("Transfer successful.")

            # Option 6: Show Account Statement
            elif choice == "6":

                # Ask for account ID
                acc_id = input("Account ID: ")

                # Get account object
                acc = bank.get_account(acc_id)

                # Print all transactions
                for txn in acc.statement():
                    print(txn)

                # Print current balance
                print("Balance:", acc.get_balance())

            # Option 7: Exit Program
            elif choice == "7":

                # Break loop and close program
                break

        # Catch and display errors
        except Exception as e:
            print("Error:", e)


# Run menu function when file is executed directly
if __name__ == "__main__":
    menu()
