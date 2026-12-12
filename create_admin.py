
import getpass
from auth import create_admin


def main():
    print("\n===== DB ACCESS GOVERNANCE =====")
    print("     INITIAL ADMIN SETUP")
    print("================================\n")

    username = input("Enter admin username: ").strip()
    email = input("Enter admin email: ").strip()

    if not username or not email:
        print("Username and email cannot be empty.")
        return

    password = getpass.getpass("Enter admin password: ")
    confirm_password = getpass.getpass("Confirm password: ")

    if not password:
        print("Password cannot be empty.")
        return

    if len(password) > 72:
        print("Password must be 72 bytes or fewer for bcrypt.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    try:
        admin_id = create_admin(
            username,
            email,
            password
        )

        print("\nAdministrator created successfully!")
        print("Admin ID:", admin_id)
        print("Username:", username)

    except Exception as error:
        print("\nFailed to create administrator.")
        print("Reason:", error)


if __name__ == "__main__":
    main()
