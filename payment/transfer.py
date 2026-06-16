from log.logging import *

def transfer(user_money):
    print("\n--- CHUYỂN TIỀN ---")
    phone_number = input("Nhập số điện thoại người nhận: ")

    # Kiểm tra định dạng số điện thoại
    if not phone_number.isdigit() or len(phone_number) != 10:
        print("Lỗi: Số điện thoại không hợp lệ (Phải đúng 10 số).")
        return user_money

    try:
        payment = int(input("Nhập số tiền cần chuyển: "))

        # Bẫy lỗi tiền âm hoặc bằng 0
        if payment <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {payment} VND."
            )
            raise ValueError("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        # Bẫy lỗi không đủ số dư
        if payment > user_money:
            logging.error(
                f"InsufficientBalanceError: Attempted to transfer {payment} "
                f"VND with balance {user_money} VND."
            )
            raise ValueError("Giao dịch thất bại: Số dư của bạn không đủ.")

        # Bẫy lỗi giao dịch giá trị cao (Cảnh báo nhưng vẫn thực hiện)
        if payment >= 10000000:
            logging.warning(
                f"High value transaction detected: {payment} "
                f"VND to {phone_number}"
            )

        # Chuyển tiền thành công
        user_money -= payment
        print(f"\nChuyển tiền thành công tới số điện thoại {phone_number}.")
        print(f"Số tiền đã chuyển: {payment:,} VND")
        print(f"Số dư còn lại: {user_money:,} VND")

        logging.info(
            f"Transfer successful: -{payment} VND to {phone_number}. "
            f"Current Balance: {user_money}"
        )

    except ValueError as e:
        error_msg = str(e)
        if "invalid literal for int()" in error_msg:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
        else:
            print(f"\n{error_msg}")

    return user_money  # Bắt buộc phải return để cập nhật lại số dư ở main