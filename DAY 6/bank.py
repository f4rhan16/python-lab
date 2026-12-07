account_number = int(input("Enter Account Number: "))
name = input("Enter Account Holder Name: ")
balance = float(input("Enter the initial Balance: "))

bank = {
  "account_number": account_number,
  "name": name,
  "balance": balance
}

print("Welcome to the Bank")
print("Account Holder:", bank["name"])
print("Account Number:", bank["account_number"])
print("Account Balance:", bank["balance"])

while True:
  print("\nChoose an option:")
  print("1. Deposit")
  print("2. Withdraw")
  print("3. Check Balance")
  print("4. Exit")

  choice = input("Enter choice (1-4): ")

  if choice == "1":
    amount = float(input("Enter deposit amount: "))
    bank["balance"] += amount
    print("Deposit successful! Updated Balance:", bank["balance"])

  elif choice == "2":
    amount = float(input("Enter withdrawl amount: "))
    if amount <= bank["balance"]:
      bank["balance"] -= amount
      print("Withdrawal successful! Updated Balance:", bank["balance"])
    else:
      print("Insufficient balance!")

  elif choice == "3":
    print("Current Balance:", bank["balance"])

  elif choice == "4":
    print("Thank You for using our bank")
    break

  else:
    print("Invalid Choice. Please try again.")


