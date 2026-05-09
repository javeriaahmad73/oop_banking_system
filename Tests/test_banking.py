import unittest
from src.models import SavingsAccount, CurrentAccount
from src.services import Bank


class TestBanking(unittest.TestCase):

    # This method runs before every test
    def setUp(self):

        # Create bank object
        self.bank = Bank()

        # Create savings account
        self.acc1 = SavingsAccount("1", "Ali")

        # Create current account with overdraft limit
        self.acc2 = CurrentAccount("2", "Ahmed", 1000)

        # Open accounts in bank
        self.bank.open_account(self.acc1)
        self.bank.open_account(self.acc2)

    # Test successful deposit
    def test_deposit(self):
        self.acc1.deposit(100)

        # Check updated balance
        self.assertEqual(self.acc1.get_balance(), 100)

    # Test invalid negative deposit
    def test_invalid_deposit(self):

        # ValueError should occur
        with self.assertRaises(ValueError):
            self.acc1.deposit(-10)

    # Test zero deposit
    def test_zero_deposit(self):

        # Zero amount should not be accepted
        with self.assertRaises(ValueError):
            self.acc1.deposit(0)

    # Test successful withdrawal
    def test_withdraw(self):

        # Add money first
        self.acc1.deposit(200)

        # Withdraw amount
        self.acc1.withdraw(50)

        # Check remaining balance
        self.assertEqual(self.acc1.get_balance(), 150)

    # Test withdrawal with insufficient balance
    def test_withdraw_insufficient_balance(self):

        # Error should occur because balance is 0
        with self.assertRaises(ValueError):
            self.acc1.withdraw(100)

    # Test zero withdrawal
    def test_zero_withdraw(self):

        # Zero withdrawal should raise error
        with self.assertRaises(ValueError):
            self.acc1.withdraw(0)

    # Test money transfer between accounts
    def test_transfer(self):

        # Deposit amount in sender account
        self.acc1.deposit(500)

        # Transfer money
        self.bank.transfer("1", "2", 200)

        # Check sender balance
        self.assertEqual(self.acc1.get_balance(), 300)

        # Check receiver balance
        self.assertEqual(self.acc2.get_balance(), 200)

    # Test transfer to same account
    def test_transfer_same_account(self):

        # Should raise error
        with self.assertRaises(ValueError):
            self.acc1.transfer(self.acc1, 100)

    # Test negative transfer amount
    def test_transfer_negative_amount(self):

        # Negative transfer should fail
        with self.assertRaises(ValueError):
            self.bank.transfer("1", "2", -100)

    # Test duplicate account creation
    def test_open_duplicate_account(self):

        # Opening same account again should fail
        with self.assertRaises(ValueError):
            self.bank.open_account(self.acc1)

    # Test account retrieval
    def test_get_account(self):

        # Get account using account number
        acc = self.bank.get_account("1")

        # Check account owner
        self.assertEqual(acc.owner, "Ali")

    # Test overdraft feature in current account
    def test_overdraft_allowed(self):

        # Withdraw using overdraft
        self.acc2.withdraw(500)

        # Balance becomes negative
        self.assertEqual(self.acc2.get_balance(), -500)

    # Test overdraft limit exceeded
    def test_overdraft_exceeded(self):

        # Withdrawal above overdraft limit should fail
        with self.assertRaises(ValueError):
            self.acc2.withdraw(2000)

    # Test string representation of account
    def test_account_string_representation(self):

        # Check __str__ method output
        self.assertEqual(str(self.acc1), "Account(1, Ali)")


# Run all unit tests
if __name__ == "__main__":
    unittest.main()
