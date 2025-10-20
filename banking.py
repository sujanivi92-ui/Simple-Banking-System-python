# Simple Banking System

balance = 10000  # starting balance
print("🏦 Welcome to the Simple Banking System!")
print("Options: deposit | withdraw | balance | quit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Deposit money
    if choice == "deposit":
        amount = float(input("Enter amount to deposit: ₹"))
        if amount <= 0:
            print("⚠️ Please enter a positive amount.")
            continue  # skip invalid deposit
        balance += amount
        print(f"✅ ₹{amount:.2f} deposited successfully.")
        print(f"💰 Current Balance: ₹{balance:.2f}")

    # Withdraw money
    elif choice == "withdraw":
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("⚠️ Please enter a positive amount.")
            continue
        elif amount > balance:
            print("❌ Insufficient balance!")
            continue
        balance -= amount
        print(f"✅ ₹{amount:.2f} withdrawn successfully.")
        print(f"💰 Current Balance: ₹{balance:.2f}")

    # Display balance
    elif choice == "balance":
        print(f"💰 Your Current Balance: ₹{balance:.2f}")

    # Quit the program
    elif choice == "quit":
        print("👋 Thank you for using the Banking System!")
        break  # exit the loop

    # Placeholder for any future feature (using pass)
    elif choice == "pass":
        pass

    # Invalid choice
    else:
        print("❓ Invalid option! Please choose deposit, withdraw, balance, or quit.")

else:
    print("✅ Banking session ended successfully.")
