class BankRepository:
    def get_account(self, account_number):
        raise NotImplementedError()

class BankService:
    def __init__(self, repository):
        self.repository = repository

    def get_balance(self, account_number):
        account = self.repository.get_account(account_number)
        if account is None:
            raise ValueError("Account not found")
        return account.getBalance()