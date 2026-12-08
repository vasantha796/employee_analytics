import sqlite3
#establishing dbase connection
conn = sqlite3.connect("ticket.db")

#create curson
cursor = conn.cursor()

#users table
def create_tables():
    cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
     )
        """)
        #movies table 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_name TEXT NOT NULL,
            show_time TEXT NOT NULL,
            price REAL NOT NULL,
            available_seats INTEGER NOT NULL
        )
    """)
    #booking_table
    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS bookings(
        booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        movie_id INTEGER,
        tickets INTEGER,
        total_amount REAL,
        status TEXT DEFAULT 'confirmed',
        FOREIGN KEY(user_id) REFERENCES users(user_id),
        FOREIGN KEY(movie_id) REFERENCES movies(movie_id)
        )
        """)
    conn.commit()
    print("Database created successfully!!")

create_tables()
conn.close()


