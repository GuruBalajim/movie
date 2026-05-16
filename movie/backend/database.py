import pymysql

def get_connection():
    try:
        # NOTE: Adjust credentials as per local MySQL setup
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='', # Add local password if needed
            database='cineverse_db',
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except pymysql.MySQLError as e:
        print(f"Database Connection Error: {e}")
        return None

def init_db():
    print("Initialize database manually using schema.sql in MySQL before running features.")
