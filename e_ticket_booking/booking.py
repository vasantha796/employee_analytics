import sqlite3


class Booking:

    def __init__(self):
        self.db_name = "ticket.db"

    # 1. BOOK TICKET
    def book_ticket(self, user_id):

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:

            cursor.execute(
                "SELECT * FROM movies WHERE available_seats > 0"
            )

            movies = cursor.fetchall()

            if not movies:
                print("No movies available!")
                return

            print("\n----- AVAILABLE MOVIES -----")

            for movie in movies:
                print(
                    f"ID: {movie[0]} | "
                    f"Name: {movie[1]} | "
                    f"Time: {movie[2]} | "
                    f"Price: ₹{movie[3]} | "
                    f"Seats: {movie[4]}"
                )

            movie_id = int(input("\nEnter movie ID: "))

            cursor.execute(
                "SELECT * FROM movies WHERE movie_id = ?",
                (movie_id,)
            )

            movie = cursor.fetchone()

            if movie is None:
                print("Invalid movie ID!")
                return

            available_seats = movie[4]
            price = movie[3]

            tickets = int(input("Enter number of tickets: "))

            if tickets <= 0:
                print("Enter valid number of tickets!")
                return

            if tickets > available_seats:
                print("Not enough seats available!")
                return

            total_amount = tickets * price

            print("\nTotal amount: ₹", total_amount)

            confirm = input("Confirm booking? (yes/no): ").strip().lower()

            if confirm != "yes":
                print("Booking cancelled!")
                return

            cursor.execute(
                """INSERT INTO bookings
                (user_id, movie_id, tickets, total_amount)
                VALUES (?, ?, ?, ?)""",
                (user_id, movie_id, tickets, total_amount)
            )

            cursor.execute(
                """UPDATE movies
                SET available_seats = available_seats - ?
                WHERE movie_id = ? AND available_seats >= ?""",
                (tickets, movie_id, tickets)
            )

            if cursor.rowcount == 0:
                raise Exception("Seats are no longer available!")

            booking_id = cursor.lastrowid

            conn.commit()

            print("\nBooking successful!")
            print("Booking ID:", booking_id)
            print("Total amount: ₹", total_amount)

        except ValueError:
            conn.rollback()
            print("Enter valid numeric values!")

        except Exception as e:
            conn.rollback()
            print("Booking failed:", e)

        finally:
            conn.close()

    # 2. VIEW BOOKING HISTORY
    def view_booking_history(self, user_id):

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:

            cursor.execute("""
                SELECT
                    bookings.booking_id,
                    movies.movie_name,
                    movies.show_time,
                    bookings.tickets,
                    bookings.total_amount,
                    bookings.status
                FROM bookings
                INNER JOIN movies
                ON bookings.movie_id = movies.movie_id
                WHERE bookings.user_id = ?
            """, (user_id,))

            bookings = cursor.fetchall()

            if not bookings:
                print("No booking history found!")

            else:

                print("\n----- MY BOOKING HISTORY -----")

                for booking in bookings:

                    print("\nBooking ID:", booking[0])
                    print("Movie:", booking[1])
                    print("Show Time:", booking[2])
                    print("Tickets:", booking[3])
                    print("Total Amount: ₹", booking[4])
                    print("Status:", booking[5])

        except sqlite3.Error as e:
            print("Database error:", e)

        finally:
            conn.close()

    # 3. CANCEL BOOKING
    def cancel_booking(self, user_id):

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:

            booking_id = int(input("Enter booking ID to cancel: "))

            cursor.execute("""
                SELECT movie_id, tickets, status
                FROM bookings
                WHERE booking_id = ? AND user_id = ?
            """, (booking_id, user_id))

            booking = cursor.fetchone()

            if booking is None:
                print("Booking not found!")
                return

            movie_id = booking[0]
            tickets = booking[1]
            status = booking[2]

            if status and status.lower() == "cancelled":
                print("Already cancelled!")
                return

            cursor.execute("""
                UPDATE bookings
                SET status = 'Cancelled'
                WHERE booking_id = ?
                AND user_id = ?
                AND LOWER(status) = 'confirmed'
            """, (booking_id, user_id))

            if cursor.rowcount == 0:
                print("Booking cannot be cancelled!")
                return

            cursor.execute("""
                UPDATE movies
                SET available_seats = available_seats + ?
                WHERE movie_id = ?
            """, (tickets, movie_id))

            if cursor.rowcount == 0:
                raise Exception("Movie record not found!")

            conn.commit()

            print("\nBooking cancelled successfully!")
            print("Booking ID:", booking_id)
            print("Seats restored:", tickets)

        except ValueError:
            conn.rollback()
            print("Enter a valid booking ID!")

        except Exception as e:
            conn.rollback()
            print("Cancellation failed:", e)

        finally:
            conn.close()
