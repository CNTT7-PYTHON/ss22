import logging

logging.basicConfig(
    filename="momo_transactions.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)