import sqlite3


class User:

    def __init__(self):
        self.db_name = "ticket.db"

    def register_user(self):
        username = input("Enter username: ")
        password = input("Enter password: ")

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            cursor.execute(
                "SELECT * FROM users WHERE username = ?",
                (username,)
            )
            existing_user = cursor.fetchone()

            if existing_user:
                print("Username already exists!")
            else:
                cursor.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, password)
                )
                conn.commit()
                print("Registration successful!")
        except sqlite3.Error as e:
            print("Database error:", e)
        finally:
            conn.close()

    def login_user(self):
        username = input("Enter username: ")
        password = input("Enter password: ")

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            cursor.execute(
                "SELECT * FROM users WHERE username = ? AND password = ?",
                (username, password)
            )
            user = cursor.fetchone()

            if user:
                print("Welcome", username)
                return user[0]
            else:
                print("Invalid username or password!")
                return None
        except sqlite3.Error as e:
            print("Database error:", e)
            return None
        finally:
            conn.close()
