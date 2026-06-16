class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self,account_number:str, account_name:str):
        self.account_number = account_number

        self.account_name = account_name

        self.__balance = 0

    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self._account_name
    
    @account_name.setter
    def account_name(self,new_name:str):
        new_name = new_name.strip().upper()

        if new_name == "":
            print("Tên không được để trống")
            return
        self._account_name = new_name
    @staticmethod
    def validate_account_number(account_number:str):
        return account_number.isdigit() and len(account_number) == 10
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee <0:
            print("Phí giao dịch không được âm")
            return False
        
        cls.transaction_fee = new_fee
        return True

    def deposit(self,amount):
        if amount <=0:
            print("Số tiền nạp phải lớn hơn 0")
            return False

        self.__balance += amount
        return True
    def withdraw(self,amount):
        if amount <= 0:
            print("Số tiền rút phải lớn hơn 0")
            return False
        total = amount + BankAccount.transaction_fee

        if self.__balance < total:
            print("Số dư không đủ")
            return False
        self.__balance -= total
        return True
    def display_info(self):
        print("thông tin tài khoản")
        print(f"Tên ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance}")
        print(f"Phí giao dịch: {self.transaction_fee}")
def main():
    current_account = None
    choice = 0
    while choice != 6:
        print('''===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
''')
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                while True:
                    account_number = input("Nhập số tài khoản: ")
                    if BankAccount.validate_account_number(account_number):
                        break
                    print("STK không hợp lệ")

                account_name = input("Nhập tên tài khoản: ")
                current_account = BankAccount(account_number,account_name)
                print("Mở tài khoản thành công")
                print(f"Số tài khoản: {account_number}")
                print(f"Tên chủ tài khoản: {account_name}")
            case "2":
                if current_account is None:
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    print("Thông tin tài khoản")
                    current_account.display_info()
            case "3":
                if current_account is None:
                    print("Vui lòng mở tài khoản trước")
                else:
                    print("Nạp/Rút")
                    option = 0
                    while option != 2:
                        print("1.Nạp tiền")
                        print("2.Rút tiền")
                        option = input("Chọn loại giao dịch: ")
                        match option:
                            case "1":
                                amount = int(input("Nhập số tiền: "))
                                if current_account.deposit(amount):
                                    print("Nạp tiền thành công")
                                    print(f"Số dư hiện tại: {current_account.balance}")
                                    break
                            case "2":
                                amount = int(input("Nhập số tiền: "))
                                if current_account.withdraw(amount):
                                    print(f"Rút tiền thành công -{amount}")
                                    print(f"Phí giao dịch {current_account.transaction_fee}")
                                    print(f"Số dư mới: {current_account.balance}")
                                    break
            case "4":
                if current_account is None:
                    print("Vui lòng mở tài khoản trước")
                else:
                    print("---Cập nhật tên chủ tài khoản---")
                    old_name = current_account.account_name
                    new_name_input = input("Nhập tên mới: ")
                    current_account.account_name = new_name_input

                    if current_account.account_name != old_name:
                        print(f"Cập nhật tên thành công. Tên mới: {current_account.account_name}")
            case "5":
                print("---Đổi phí giao dihcj hệ thống---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee}")
                input_new_fee_trasaction = int(input("Nhập phí giao dihcj mới: "))

                if BankAccount.update_transaction_fee(input_new_fee_trasaction):
                    print(f"Đã cập nhật phí giao dịch thành: {BankAccount.transaction_fee}")
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lỗi. Vui lòng nhập lại")
if __name__ == "__main__":
    main()