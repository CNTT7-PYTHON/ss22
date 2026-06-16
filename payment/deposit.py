from log.logging import *

# amount = 100000; 


def deposit(user_money):
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    try:
        # Ép kiểu int vì tiền VND không dùng số thập phân (float)
        input_money = int(input("Nhập số tiền cần nạp: "))

        if input_money <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {input_money} VND."
            )
            # Dùng raise để ép chương trình nhảy xuống khối except xử lý
            raise ValueError("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        # Nạp thành công
        user_money += input_money
        print(f"\nNạp tiền thành công: +{input_money:,} VND")
        print(f"Số dư hiện tại: {user_money:,} VND")

        logging.info(
            f"Deposit successful: +{input_money} VND. "
            f"Current Balance: {user_money}"
        )

    except ValueError as e:
        error_msg = str(e)
        # Nếu lỗi do người dùng nhập chữ thay vì nhập số
        if "invalid literal for int()" in error_msg:
            logging.error("ValueError: Invalid numeric input for deposit.")
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
        else:
            # Nếu lỗi do ta chủ động raise (số tiền âm/bằng 0)
            print(f"\n{error_msg}")

    return user_money  # Bắt buộc phải return để cập nhật lại số dư ở main