import hashlib

database = {}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

while True:
    print("\n1- Add account\n2- View account\n3- Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        account = input("Enter account name: ")
        password = input("Enter password: ")
        database[account] = hash_password(password)
        print(f"Account '{account}' added successfully.")
    elif choice == "2":
        account = input("Enter account name: ")
        if account in database:
            print(f"Hashed password: {database[account]}")
        else:
            print("Account not found.")
    elif choice == "3":
        break
    else:
        print("Invalid option")
