class NetflixAccount:
    """
    Netflix Account Class
    Demonstrates OOP concepts:
    - Encapsulation
    - Property
    - Static Method
    - Class Method
    """

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        """
        Return masked password instead of real password.
        """
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Validate password length before updating.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        """
        Read-only property for plan.
        """
        return self.__plan

    @staticmethod
    def validate_email(email):
        """
        Check email format.
        """
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """
        Update profile limit for all accounts.
        """
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        """
        Add new profile if limit not reached.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công!")

    def upgrade_plan(self, new_plan):
        """
        Upgrade account plan.
        """
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ!")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        """
        Display account information.
        """
        print("\n===== ACCOUNT INFORMATION =====")
        print(f"Platform : {NetflixAccount.platform_name}")
        print(f"Email    : {self.email}")
        print(f"Password : {self.password}")
        print(f"Plan     : {self.plan}")

        if self.profiles:
            print("Profiles :")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"  {index}. {profile}")
        else:
            print("Profiles : No profiles")

        print("================================\n")


def display_menu():
    """
    Display main menu.
    """
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")


def main():
    """
    Main program.
    """
    current_account = None

    while True:
        display_menu()

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            email = input("Nhập Email: ")

            if not NetflixAccount.validate_email(email):
                print(
                    "Email không hợp lệ, vui lòng chứa ký tự '@' và '.'"
                )
                continue

            account = NetflixAccount(email)

            while True:
                try:
                    password = input("Nhập Mật khẩu: ")
                    account.password = password
                    break

                except ValueError as error:
                    print(error)

            current_account = account
            print("Đăng ký tài khoản thành công!")

        elif choice == "2":
            if current_account is None:
                print(
                    "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                )
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print(
                    "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                )
                continue

            profile_name = input("Nhập tên Profile: ")
            current_account.add_profile(profile_name)

        elif choice == "4":
            if current_account is None:
                print(
                    "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                )
                continue

            print("\nDanh sách gói cước:")
            print("1. Basic")
            print("2. Standard")
            print("3. Premium")

            plan_choice = input("Chọn gói: ")

            if plan_choice == "1":
                current_account.upgrade_plan("Basic")
            elif plan_choice == "2":
                current_account.upgrade_plan("Standard")
            elif plan_choice == "3":
                current_account.upgrade_plan("Premium")
            else:
                print("Lựa chọn không hợp lệ!")

        elif choice == "5":
            try:
                new_limit = int(
                    input("Nhập giới hạn Profile mới: ")
                )

                if new_limit <= 0:
                    print("Giới hạn phải lớn hơn 0")
                    continue

                NetflixAccount.update_max_profiles(new_limit)

                print(
                    f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}"
                )

            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")

        elif choice == "6":
            print("Thoát chương trình...")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()