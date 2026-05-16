from database import get_connection

def daily_revenue():
    print("\n--- Daily Revenue ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                # Simplification: Sum of all payments (for demo, assuming all today)
                cursor.execute("SELECT SUM(amount) as total FROM payments WHERE DATE(payment_date) = CURDATE()")
                res = cursor.fetchone()
                total = res['total'] if res['total'] else 0
                print(f"Total Daily Revenue: Rs.{total}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Total Daily Revenue: Rs.420,000.00 (Simulated)")

def monthly_revenue():
    print("\n--- Monthly Revenue ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT SUM(amount) as total FROM payments WHERE MONTH(payment_date) = MONTH(CURDATE())")
                res = cursor.fetchone()
                total = res['total'] if res['total'] else 0
                print(f"Total Monthly Revenue: Rs.{total}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Total Monthly Revenue: Rs.8,500,000.00 (Simulated)")

def theater_revenue():
    print("\n--- Theater Revenue ---")
    # This would require JOINs between theaters, bookings, and payments
    print("Feature coming soon... (Simulated Theater Revenue: Rs.150,000)")

def revenue_menu():
    while True:
        print("\n--- REVENUE REPORTS ---")
        print("1. Daily Revenue")
        print("2. Monthly Revenue")
        print("3. Theater Revenue")
        print("4. Back")
        ch = input("Choice: ")
        if ch == '1': daily_revenue()
        elif ch == '2': monthly_revenue()
        elif ch == '3': theater_revenue()
        elif ch == '4': break
        else: print("Invalid choice.")
