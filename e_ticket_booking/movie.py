import sqlite3


class Movie:

    def __init__(self):
        self.db_name = "ticket.db"

    # 1. DISPLAY ALL MOVIES
    def display_movies(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:
            cursor.execute(
                "SELECT movie_id, movie_name, show_time, price, available_seats FROM movies"
            )
            movies = cursor.fetchall()

            if not movies:
                print("No movies available!")
                return

            print("\n----- MOVIES LIST -----")
            for movie in movies:
                print(
                    f"ID: {movie[0]} | "
                    f"Name: {movie[1]} | "
                    f"Time: {movie[2]} | "
                    f"Price: ₹{movie[3]} | "
                    f"Seats: {movie[4]}"
                )

        except sqlite3.Error as e:
            print("Database error:", e)

        finally:
            conn.close()

    # 2. SEARCH MOVIE
    def search_movie(self):
        keyword = input("Enter movie name to search: ").strip()

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:
            cursor.execute(
                """SELECT movie_id, movie_name, show_time, price, available_seats
                FROM movies
                WHERE movie_name LIKE ?""",
                (f"%{keyword}%",)
            )
            movies = cursor.fetchall()

            if not movies:
                print("No matching movies found!")
                return

            print("\n----- SEARCH RESULTS -----")
            for movie in movies:
                print(
                    f"ID: {movie[0]} | "
                    f"Name: {movie[1]} | "
                    f"Time: {movie[2]} | "
                    f"Price: ₹{movie[3]} | "
                    f"Seats: {movie[4]}"
                )

        except sqlite3.Error as e:
            print("Database error:", e)

        finally:
            conn.close()
