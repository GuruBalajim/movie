from database import get_connection

def add_movie():
    print("\n--- Add Movie ---")
    title = input("Movie Title: ")
    genre = input("Genre: ")
    lang = input("Language: ")
    duration = input("Duration (mins): ")
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO movies (title, genre, language, duration_mins) VALUES (%s, %s, %s, %s)"
                cursor.execute(sql, (title, genre, lang, duration))
            conn.commit()
            print("\n==== MOVIE ADDED ====")
            print(f"Movie Name: {title}")
            print(f"Genre: {genre}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("\n==== MOVIE ADDED (Simulated) ====")
        print(f"Movie Name: {title}")

def delete_movie():
    print("\n--- Delete Movie ---")
    m_id = input("Enter Movie ID to delete: ")
    
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("UPDATE movies SET status='Inactive' WHERE id=%s", (m_id,))
            conn.commit()
            print(f"\nMovie ID {m_id} marked as Inactive.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print(f"\nMovie ID {m_id} deleted (Simulated).")

def view_movies():
    print("\n--- All Active Movies ---")
    conn = get_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM movies WHERE status='Active'")
                movies = cursor.fetchall()
                print(f"{'ID':<5} | {'Title':<20} | {'Genre':<15} | {'Language':<10}")
                print("-" * 60)
                for m in movies:
                    print(f"{m['id']:<5} | {m['title']:<20} | {m['genre']:<15} | {m['language']:<10}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("1 | Leo | Action | Tamil")
        print("2 | Avatar 2 | Sci-Fi | English")

def movie_menu():
    while True:
        print("\n--- MOVIE MANAGEMENT ---")
        print("1. Add Movie")
        print("2. Delete Movie")
        print("3. View Movies")
        print("4. Back")
        ch = input("Choice: ")
        if ch == '1': add_movie()
        elif ch == '2': delete_movie()
        elif ch == '3': view_movies()
        elif ch == '4': break
        else: print("Invalid choice.")
