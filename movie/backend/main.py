import sys
import auth
import movies
import bookings
import payments
import snacks
import revenue
import employees

def admin_dashboard():
    while True:
        print("\n" + "="*30)
        print("ADMIN DASHBOARD")
        print("="*30)
        print("1. Movie Management")
        print("2. Booking Management")
        print("3. Payment Simulation")
        print("4. Revenue Reports")
        print("5. Logout")
        
        ch = input("Choice: ")
        if ch == '1': movies.movie_menu()
        elif ch == '2': bookings.booking_menu()
        elif ch == '3': payments.payment_menu()
        elif ch == '4': revenue.revenue_menu()
        elif ch == '5': break
        else: print("Invalid Choice.")

def vendor_dashboard():
    while True:
        print("\n" + "="*30)
        print("VENDOR DASHBOARD")
        print("="*30)
        print("1. Snack Inventory")
        print("2. Employee Management")
        print("3. Logout")
        
        ch = input("Choice: ")
        if ch == '1': snacks.snack_menu()
        elif ch == '2': employees.employee_menu()
        elif ch == '3': break
        else: print("Invalid Choice.")

def main():
    print("\n" + "*"*40)
    print("Welcome to CineVerse Backend System")
    print("*"*40)
    
    while True:
        print("\n1. Login")
        print("2. Exit")
        ch = input("Choice: ")
        
        if ch == '1':
            role = auth.login()
            if role == 'Admin':
                admin_dashboard()
            elif role == 'Vendor':
                vendor_dashboard()
        elif ch == '2':
            print("Exiting System. Goodbye!")
            sys.exit()
        else:
            print("Invalid Choice.")

if __name__ == "__main__":
    main()
