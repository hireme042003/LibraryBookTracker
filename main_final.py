#CIS261
#Keisha Anderson
#Week 2 Library Book Tracker

from datetime import datetime


def display_welcome():
    today = datetime.now()
    date_string = today.strftime("%Y-%m-%d")

    print("=" * 50)
    print("Library Book Return System")
    print(f"Date: {date_string}")
    print("=" * 50)
    print("Instructions:")
    print("- Enter book information when prompted.")
    print("- Type ESC to end book return process when finished.")
    print("- Late fee: $0.25 per day after 14 days.")
    print("- Damage fees: Good = $0, Fair = $5, Damaged = $15")
    print("=" * 50)


def get_book_info():
    title = input("Enter book title (or ESC to quit): ")

    if title.upper() == "ESC":
        return None, None, None, None

    borrower = input("Enter borrower name: ")
    days = int(input("Enter number of days borrowed: "))
    condition = input("Enter condition (Good, Fair, Damaged): ")

    return title, borrower, days, condition


def calculate_fee(days_borrowed, condition):
    fee = 0

    if days_borrowed > 14:
        fee += (days_borrowed - 14) * 0.25

    if condition.lower() == "fair":
        fee += 5
    elif condition.lower() == "damaged":
        fee += 15

    return fee


def display_book_summary(title, borrower, days, condition, fee):
    print("\n--- Book Return Summary ---")
    print(f"Title: {title}")
    print(f"Borrower: {borrower}")
    print(f"Days Borrowed: {days}")
    print(f"Condition: {condition}")
    print(f"Fee: ${fee:.2f}\n")


def display_summary(total_books, total_fees):
    print("\n=== End of Day Summary ===")
    print(f"Total Books Processed: {total_books}")
    print(f"Total Fees Collected: ${total_fees:.2f}")


def main():
    total_books = 0
    total_fees = 0

    display_welcome()

    while True:
        title, borrower, days, condition = get_book_info()

        if title is None:
            break

        fee = calculate_fee(days, condition)
        display_book_summary(title, borrower, days, condition, fee)

        total_books += 1
        total_fees += fee

    display_summary(total_books, total_fees)


main()
