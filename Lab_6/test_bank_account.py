import unittest
from bank_account import BankAccount

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("123", 100)

    def test_create_account(self):
        self.assertEqual(self.account.accountNumber, "123")
        self.assertEqual(self.account.getBalance(), 100)

    def test_default_balance(self):
        account = BankAccount("123")
        self.assertEqual(account.getBalance(), 0)

    def test_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("123", -100)

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.getBalance(), 150)

    def test_zero_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)
        self.assertEqual(self.account.getBalance(), 100)

    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-50)
        self.assertEqual(self.account.getBalance(), 100)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.getBalance(), 70)

    def test_withdraw_all(self):
        self.account.withdraw(100)
        self.assertEqual(self.account.getBalance(), 0)

    def test_insufficient_funds(self):
        with self.assertRaises(ValueError) as context:
            self.account.withdraw(150)
        self.assertEqual(str(context.exception), "Insufficient funds")
        self.assertEqual(self.account.getBalance(), 100)

    def test_zero_withdraw(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)
        self.assertEqual(self.account.getBalance(), 100)

    def test_negative_withdraw(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-30)
        self.assertEqual(self.account.getBalance(), 100)

    def test_balance_after_operations(self):
        self.account.deposit(50)
        self.account.withdraw(20)
        self.assertEqual(self.account.getBalance(), 130)