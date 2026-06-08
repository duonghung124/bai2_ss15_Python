
atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    """Hiển thị số dư tài khoản và tiền mặt trong máy (debug)."""
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    """Nạp tiền vào tài khoản và ATM."""
    global atm_vault_balance, user_account_balance
    if amount <= 0:
        return False
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    """Kiểm tra điều kiện rút tiền và trả về trạng thái."""
    fee = 1100
    total_deduction = amount + fee
    
    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "NOT_MULTIPLE"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(amount):
    """Thực hiện trừ tiền thực tế sau khi đã kiểm tra."""
    global atm_vault_balance, user_account_balance
    fee = 1100
    user_account_balance -= (amount + fee)
    atm_vault_balance -= amount
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    """Hàm chính điều khiển luồng chương trình."""
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        
        if choice == '1':
            display_balances()
        elif choice == '2':
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                if deposit_money(amount):
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
                else:
                    print("Số tiền không hợp lệ.")
            except ValueError:
                print("Vui lòng nhập số nguyên.")
        elif choice == '3':
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                
                print("Giao dịch đang xử lý...")
                if status == "OK":
                    execute_withdrawal(amount)
                elif status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ.")
                elif status == "NOT_MULTIPLE":
                    print("Số tiền rút phải là bội số của 50,000.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Tài khoản không đủ tiền (bao gồm phí).")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            except ValueError:
                print("Vui lòng nhập số nguyên.")
        elif choice == '4':
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()