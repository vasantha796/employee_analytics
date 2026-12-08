from user import User
from movie import Movie
from booking import Booking


def user_menu(user_id, movie_obj, booking_obj):

    while True:
        print("\n===== USER MENU =====")
        print("1. View Movies")
        print("2. Search Movie")
        print("3. Book Tickets")
        print("4. View Booking History")
        print("5. Cancel Booking")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            movie_obj.display_movies()

        elif choice == "2":
            movie_obj.search_movie()

        elif choice == "3":
            booking_obj.book_ticket(user_id)

        elif choice == "4":
            booking_obj.view_booking_history(user_id)

        elif choice == "5":
            booking_obj.cancel_booking(user_id)

        elif choice == "6":
            print("Logged out successfully!")
            break

        else:
            print("Invalid choice! Please try again.")


def main():

    user_obj = User()
    movie_obj = Movie()
    booking_obj = Booking()

    while True:
        print("\n===== E-TICKET BOOKING SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            user_obj.register_user()

        elif choice == "2":
            user_id = user_obj.login_user()

            if user_id is not None:
                print("\nLogin successful!")
                user_menu(user_id, movie_obj, booking_obj)
            else:
                print("\nLogin failed! Please check your credentials.")

        elif choice == "3":
            print("Thank you for using E-Ticket Booking System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
