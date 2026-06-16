# import logging
# Cách 1
from payment.deposit import deposit
from payment.transfer import transfer
# Cách 2
# import deposit
# Cách 3
# import deposit as d
# cách 4 - không khuyến khích
# from payment.deposit import *
# from payment.transfer import *

# logging.basicConfig(
#     filename="momo_transactions.log",
#     filemode="a",
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
# )

from log.logging import *


def menu():
    """Hiển thị Menu giao diện CLI."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")


def check_balance(user_money):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {user_money:,} VND")
    logging.info(f"Balance checked. Current Balance: {user_money}")


def main():
    # Số dư mặc định khi khởi chạy là 0 VNĐ theo đúng yêu cầu đề bài
    # print(amount)
    user_money = 0

    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                user_money = deposit(user_money)
            case "2":
                user_money = transfer(user_money)
            case "3":
                check_balance(user_money)
            case "4":
                print("\nCảm ơn bạn đã sử dụng dịch vụ.")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 4.")


if __name__ == "__main__":
    main()