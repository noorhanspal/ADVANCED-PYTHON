import logging

logging.basicConfig(
    filename="bank.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def withdraw(amount, balance):
    if amount > balance:
        logging.error(f"Withdrawal failed! Tried {amount}, Available {balance}")
        return balance
    else:
        logging.info(f"Withdrawal success! Amount: {amount}")
        return balance - amount

balance = 5000
balance = withdraw(2000, balance)
balance = withdraw(4000, balance)
