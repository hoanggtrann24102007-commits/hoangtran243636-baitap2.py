atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """Hiển thị số dư."""
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print("Tài khoản của bạn:", format(user_account_balance, ","))
    print("(Debug) Tiền mặt trong ATM:", format(atm_vault_balance, ","))


def deposit_money(amount):
    """Nạp tiền."""
    global atm_vault_balance
    global user_account_balance

    if amount <= 0:
        return False

    user_account_balance += amount
    atm_vault_balance += amount
    return True


def check_withdrawal_rules(amount):
    """Kiểm tra điều kiện rút tiền."""
    fee = 1100
    total = amount + fee

    if amount <= 0:
        return "INVALID"

    if amount % 50000 != 0:
        return "MULTIPLE"

    if total > user_account_balance:
        return "NO_MONEY"

    if amount > atm_vault_balance:
        return "ATM_EMPTY"

    return "OK"


def execute_withdrawal(amount):
    """Thực hiện rút tiền."""
    global atm_vault_balance
    global user_account_balance

    fee = 1100

    user_account_balance = user_account_balance - amount - fee
    atm_vault_balance = atm_vault_balance - amount

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch:", format(fee, ","))
    print("Bạn đã rút thành công", format(amount, ","), "VND")
    print("Số dư còn lại:", format(user_account_balance, ","), "VND")


def main():
    """Chương trình chính."""
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        if choice == "1":
            display_balances()

        elif choice == "2":
            amount = int(input("Nhập số tiền muốn nạp: "))

            if deposit_money(amount):
                print("Nạp tiền thành công!")
                print("Số dư hiện tại:", format(user_account_balance, ","))
            else:
                print("Số tiền không hợp lệ")

        elif choice == "3":
            amount = int(input("Nhập số tiền cần rút: "))

            result = check_withdrawal_rules(amount)

            if result == "INVALID":
                print("Số tiền không hợp lệ")

            elif result == "MULTIPLE":
                print("Số tiền rút phải là bội số của 50,000")

            elif result == "NO_MONEY":
                print("Tài khoản không đủ tiền")

            elif result == "ATM_EMPTY":
                print("Máy ATM không đủ tiền mặt để phục vụ")

            else:
                execute_withdrawal(amount)

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        else:
            print("Lựa chọn không hợp lệ")


main()