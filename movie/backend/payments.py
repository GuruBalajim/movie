from database import get_connection

def process_payment():
    print("\n--- Process Payment ---")
    bid = input("Booking ID: ")
    amt = float(input("Amount: "))
    print("Methods: 1. UPI, 2. Card, 3. Cash")
    m_ch = input("Select Method (1-3): ")
    
    method = "UPI"
    if m_ch == '2': method = "Card"
    elif m_ch == '3': method = "Cash"
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO payments (booking_id, amount, method) VALUES (%s, %s, %s)"
                cursor.execute(sql, (bid, amt, method))
            conn.commit()
            print(f"\n==== PAYMENT SUCCESS ====")
            print(f"Booking ID: {bid}")
            print(f"Amount: Rs.{amt}")
            print(f"Method: {method}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print(f"\n==== PAYMENT SUCCESS (Simulated) ====")
        print(f"Method: {method} | Amount: Rs.{amt}")

def payment_menu():
    while True:
        print("\n--- PAYMENT MODULE ---")
        print("1. Simulate Payment")
        print("2. Back")
        ch = input("Choice: ")
        if ch == '1': process_payment()
        elif ch == '2': break
        else: print("Invalid choice.")
