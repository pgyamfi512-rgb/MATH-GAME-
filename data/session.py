import sqlite3
from getpass import getpass

def create_database():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users
                     (username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()
    conn.close()

def add_user():
    username = input("Enter a username: ")
    password = getpass("Enter a password: ")
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

def login():
    username = input("Enter your username: ")
    password = getpass("Enter your password: ")
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    result = cursor.fetchone()
    if result:
        print("Login successful!")
    else:
        print("Invalid username or password.")
    conn.close()

def main():
    create_database()
    while True:
        print("\n1. Add user")
        print("2. Login")
        print("3. Quit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_user()
        elif choice == '2':
            login()
        elif choice == '3':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()