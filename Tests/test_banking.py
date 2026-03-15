import unittest
from src.models import SavingsAccount, CurrentAccount
from src.services import Bank


class TestBanking(unittest.TestCase):

    def setUp(self):
        self.bank = Bank()
        self.acc1 = SavingsAccount("1", "Ali")
        self.acc2 = CurrentAccount("2", "Ahmed", 1000)

        self.bank.open_account(self.acc1)
        self.bank.open_account(self.acc2)

    def test_deposit(self):
        self.acc1.deposit(100)
        self.assertEqual(self.acc1.get_balance(), 100)

    def test_invalid_deposit(self):
        with self.assertRaises(ValueError):
            self.acc1.deposit(-10)

    def test_withdraw(self):
        self.acc1.deposit(200)
        self.acc1.withdraw(50)
        self.assertEqual(self.acc1.get_balance(), 150)

    def test_withdraw_insufficient(self):
        with self.assertRaises(ValueError):
            self.acc1.withdraw(100)

    def test_transfer(self):
        self.acc1.deposit(500)
        self.bank.transfer("1", "2", 200)
        self.assertEqual(self.acc1.get_balance(), 300)
        self.assertEqual(self.acc2.get_balance(), 200)

    def test_transfer_same_account(self):
        with self.assertRaises(ValueError):
            self.acc1.transfer(self.acc1, 100)

    def test_open_duplicate_account(self):
        with self.assertRaises(ValueError):
            self.bank.open_account(self.acc1)

    def test_get_account(self):
        acc = self.bank.get_account("1")
        self.assertEqual(acc.owner, "Ali")

    def test_overdraft_allowed(self):
        self.acc2.withdraw(500)
        self.assertEqual(self.acc2.get_balance(), -500)

    def test_overdraft_exceeded(self):
        with self.assertRaises(ValueError):
            self.acc2.withdraw(2000)


if __name__ == "__main__":
    unittest.main()