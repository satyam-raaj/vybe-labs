import bankaccount

def main():
    start_bal=float(input("Enter starting balance: "))
    savings = bankaccount.BankAccount(start_bal)
    pay=float(input("Enter pay amount: "))
    print("i want to deposit in my account:")
    savings.deposit(pay)
    print(f"your account balance is: {savings.get_balance():.2f}")
    cash=float(input("Enter cash amount to withdraw: "))
    print("i want to withdraw in cash:")
    savings.withdraw(cash)
    print(f"your account balance is: {savings.get_balance():.2f}")
if __name__ == "__main__":
    main()