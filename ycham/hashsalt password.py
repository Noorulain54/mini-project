import hashlib
import os
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), bytes.fromhex(salt), 100000).hex()

def save_user_data(filename, username, password, salt):
    with open(filename, 'a') as file:
        file.write(f"{username} {salt} {hash_password(password, salt)}\n")

def read_user_data(filename):
    user_data = {}
    with open(filename, 'r') as file:
        for line in file:
            username, salt, _ = line.split()
            user_data[username] = salt
    return user_data

def main():
    user_filename = "user_data.txt"
    
    if not os.path.isfile(user_filename):
        open(user_filename, 'a').close()

    while True:
        choice = input("Choose an option:\n1. Sign Up\n2. Login\n3. Exit\nEnter your choice: ")
        user_data = read_user_data(user_filename)

        if choice == "1":
            username = input("Enter your username: ")
            if username in user_data:
                print("User already exists. Please choose 'Login' if you have an account.")
            else:
                password = input("Enter your password: ")
                save_user_data(user_filename, username, password, os.urandom(16).hex())
                print(f"User data for {username} has been saved.")
        elif choice == "2":
            username = input("Enter your username: ")
            if username not in user_data:
                print("User not found. Please sign up first.")
            else:
                password = input("Enter your password: ")
                if hash_password(password, user_data[username]) == user_data.get(username):
                    print("Login successful.")
                else:
                    print("Login failed. Invalid password.")
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()
