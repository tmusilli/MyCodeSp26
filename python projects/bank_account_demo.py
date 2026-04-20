from bank_account import BankAccount

account1 = BankAccount("123454", 10000)
print(account1)

account1.deposit(5000)
print(account1)

account2 = BankAccount("062204",10000)
account2.withdraw(3300)
balance = account2.get_balance()
print(balance)