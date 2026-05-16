from database import get_connection

def add_employee():
    print("\n--- Add Employee ---")
    name = input("Name: ")
    role = input("Role: ")
    salary = float(input("Salary: "))
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO employees (name, role, salary) VALUES (%s, %s, %s)"
                cursor.execute(sql, (name, role, salary))
            conn.commit()
            print("Employee added successfully.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Employee added (Simulated).")

def best_performer():
    print("\n--- Best Performer ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT name, tickets_sold FROM employees ORDER BY tickets_sold DESC LIMIT 1")
                emp = cursor.fetchone()
                if emp:
                    print(f"Best Performer: {emp['name']} ({emp['tickets_sold']} tickets sold)")
                else:
                    print("No employees found.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Best Performer: Ramesh K. (1450 tickets sold) (Simulated)")

def salary_details():
    print("\n--- Salary Details ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT name, role, salary FROM employees")
                emps = cursor.fetchall()
                print(f"{'Name':<20} | {'Role':<20} | {'Salary':<10}")
                print("-" * 55)
                for e in emps:
                    print(f"{e['name']:<20} | {e['role']:<20} | {e['salary']:<10}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Ramesh K. | Manager | 35000.00")

def employee_menu():
    while True:
        print("\n--- EMPLOYEE MANAGEMENT ---")
        print("1. Add Employee")
        print("2. Best Performer")
        print("3. Salary Details")
        print("4. Back")
        ch = input("Choice: ")
        if ch == '1': add_employee()
        elif ch == '2': best_performer()
        elif ch == '3': salary_details()
        elif ch == '4': break
        else: print("Invalid choice.")
