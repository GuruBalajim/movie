import random
from database import get_connection

def book_seats():
    print("\n--- Book Seats (Console Simulation) ---")
    movie = input("Movie Name: ")
    theater = input("Location/Theater: ")
    seats = input("Enter seats (comma separated, e.g., A1,A2): ")
    amount = float(input("Total Amount: "))
    
    bid = "CV" + str(random.randint(100000, 999999))
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO bookings (booking_id, seats, amount) VALUES (%s, %s, %s)"
                cursor.execute(sql, (bid, seats, amount))
            conn.commit()
            print("\n==== BOOKING CONFIRMED ====")
            print(f"Booking ID: {bid}")
            print(f"Movie: {movie}")
            print(f"Seats: {seats}")
            print(f"Amount: Rs.{amount}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("\n==== BOOKING CONFIRMED (Simulated) ====")
        print(f"Booking ID: {bid}")
        print(f"Movie Name: {movie}")
        print(f"Location: {theater}")
        print(f"Seats: {seats}")
        print(f"Amount: Rs.{amount}")

def cancel_booking():
    print("\n--- Cancel Booking ---")
    bid = input("Enter Booking ID: ")
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("UPDATE bookings SET status='Cancelled' WHERE booking_id=%s", (bid,))
            conn.commit()
            print(f"\nBooking {bid} cancelled successfully.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print(f"\nBooking {bid} cancelled (Simulated).")

def booking_summary():
    print("\n--- Booking Summary ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM bookings ORDER BY booking_date DESC LIMIT 5")
                bookings = cursor.fetchall()
                print(f"{'Booking ID':<15} | {'Seats':<10} | {'Amount':<10} | {'Status':<10}")
                print("-" * 55)
                for b in bookings:
                    print(f"{b['booking_id']:<15} | {b['seats']:<10} | {b['amount']:<10} | {b['status']:<10}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("CV123456 | A1,A2 | 540.00 | Confirmed")

def booking_menu():
    while True:
        print("\n--- BOOKING MANAGEMENT ---")
        print("1. Book Seats")
        print("2. Cancel Booking")
        print("3. View Recent Bookings")
        print("4. Back")
        ch = input("Choice: ")
        if ch == '1': book_seats()
        elif ch == '2': cancel_booking()
        elif ch == '3': booking_summary()
        elif ch == '4': break
        else: print("Invalid choice.")
