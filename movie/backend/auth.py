from database import get_connection

def login():
    print("\n" + "="*30)
    print("CINEVERSE LOGIN MODULE")
    print("="*30)
    
    username = input("Username: ")
    password = input("Password: ")
    
    conn = get_connection()
    if not conn:
        print("Failed to connect to database. Try fallback dummy login.")
        if username == 'admin' and password == 'admin123':
            return 'Admin'
        if username == 'vendor' and password == 'vendor123':
            return 'Vendor'
        return None

    try:
        with conn.cursor() as cursor:
            sql = "SELECT role FROM users WHERE username=%s AND password=%s"
            cursor.execute(sql, (username, password))
            result = cursor.fetchone()
            if result:
                role = result['role']
                print(f"\n==== LOGIN SUCCESS ====")
                print(f"Role: {role}")
                return role
            else:
                print("\nInvalid Credentials!")
                return None
    except Exception as e:
        print(f"Login error: {e}")
        return None
    finally:
        conn.close()
