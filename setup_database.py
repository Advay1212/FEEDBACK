import mysql.connector
<<<<<<< HEAD
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

def setup_database():
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            port=int(os.getenv('DB_PORT', 3306))
        )
        
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        db_name = os.getenv('DB_NAME', 'feedback_db')
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"Database '{db_name}' created successfully")
        
        cursor.close()
        connection.close()
        
    except Error as e:
        print(f"Error setting up database: {e}")

if __name__ == "__main__":
    setup_database()
=======
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database connection without specifying database
connection = mysql.connector.connect(
    host=os.getenv('DB_HOST', 'localhost'),
    user=os.getenv('DB_USER', 'root'),
    password=os.getenv('DB_PASSWORD'),
    port=int(os.getenv('DB_PORT', 3306))
)

cursor = connection.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS feedback_db")
print("Database 'feedback_db' created successfully!")

cursor.close()
connection.close()
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
