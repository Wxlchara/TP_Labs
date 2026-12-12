import unittest
from unittest.mock import MagicMock
from bank_account import BankAccount
from bank_service import BankRepository, BankService

class TestBankService(unittest.TestCase):
    def setUp(self):
        self.mock_repository = MagicMock(BankRepository)
        self.service = BankService(self.mock_repository)

    def test_get_balance_success(self):
        self.mock_repository.get_account.return_value = BankAccount("123", 100)
        balance = self.service.get_balance("123")
        self.assertEqual(balance, 100)
        self.mock_repository.get_account.assert_called_once_with("123")

    def test_get_balance_not_found(self):
        self.mock_repository.get_account.return_value = None
        with self.assertRaises(ValueError) as context:
            self.service.get_balance("123")
        self.assertEqual(str(context.exception), "Account not found")
        self.mock_repository.get_account.assert_called_once_with("123")