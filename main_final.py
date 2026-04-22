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
    print("- Type ESC to end book return process.")
    print("- Late fee: $0.25 per day after 14 days.")
    print("- Damage fees: Good=$0, Fair=$5, Damaged=$15")
    print("=" * 50)


def calculate_fee(days, condition):
    fee = 0

    if days > 14:
        fee += (days - 14) * 0.25

    if condition.lower() == "fair":
        fee += 5
    elif condition.lower() == "damaged":
        fee += 15

    return fee


def display_summary(title, borrower, days, condition, fee):
    print("\n--- Summary ---")
    print(f"Title: {title}")
    print(f"Borrower: {borrower}")
    print(f"Days Borrowed: {days}")
    print(f"Condition: {condition}")
    print(f"Fee: ${fee:.2f}\n")


def main():
    display_welcome()

    while True:
        title = input("Enter book title (or ESC to quit): ")

        if title.upper() == "ESC":
            print("Exiting program...")
            break

        borrower = input("Enter borrower name: ")
        days = int(input("Enter number of days borrowed: "))
        condition = input("Enter condition (Good/Fair/Damaged): ")

        fee = calculate_fee(days, condition)

        display_summary(title, borrower, days, condition, fee)


# RUN PROGRAM
main()