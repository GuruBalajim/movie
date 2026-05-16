from database import get_connection

def add_snack():
    print("\n--- Add Snack ---")
    name = input("Snack Name: ")
    price = float(input("Price: "))
    stock = int(input("Stock Quantity: "))
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO snacks (name, price, stock) VALUES (%s, %s, %s)"
                cursor.execute(sql, (name, price, stock))
            conn.commit()
            print("Snack added successfully.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Snack added (Simulated).")

def update_inventory():
    print("\n--- Update Inventory ---")
    s_id = input("Snack ID: ")
    qty = int(input("Add Quantity: "))
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("UPDATE snacks SET stock = stock + %s WHERE id = %s", (qty, s_id))
            conn.commit()
            print("Inventory updated.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Inventory updated (Simulated).")

def view_stock():
    print("\n--- Snack Inventory ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM snacks")
                snacks = cursor.fetchall()
                print(f"{'ID':<5} | {'Name':<20} | {'Price':<10} | {'Stock':<10}")
                print("-" * 55)
                for s in snacks:
                    print(f"{s['id']:<5} | {s['name']:<20} | {s['price']:<10} | {s['stock']:<10}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("1 | Popcorn | 250.0 | 100")

def snack_menu():
    while True:
        print("\n--- SNACK INVENTORY ---")
        print("1. Add Snack")
        print("2. Update Stock")
        print("3. View Stock")
        print("4. Back")
        ch = input("Choice: ")
        if ch == '1': add_snack()
        elif ch == '2': update_inventory()
        elif ch == '3': view_stock()
        elif ch == '4': break
        else: print("Invalid choice.")
