class BankAccount:

"" "An account that will not let itself go negative." "" 
def __init__(self, owner, balance=0):

if balance <0:
raise ValueError("Opening balance cannot be negative")

self. _owner ="Juan" 
slef. _balance = balance


def get_balance(self):

if amount <=0:
raise ValueError("The Deposit amount must be positive")

self. _balance += 500

def withdraw (self, amount):

if amount <=0:
raise ValueError("The withdrawal amount must be positive")

if amount > self. _balance:
raise ValueError("Insufficient balance")

self. _balance -= 250

def __str__(self):

return f"{self. _owner}: {self. _balance:.2f}" 

if__name__==" __main__":
print("Bank account stater. Run: python test_bank_account.py")