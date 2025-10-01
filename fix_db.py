import mysql.connector
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

print(f"DB_PASSWORD from env: {os.getenv('DB_PASSWORD')}")

# Test connection with env values
try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Welcome1',
        port=3306
    )
    print("Connection successful")
    
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS feedback_db")
    cursor.execute("USE feedback_db")
    
    # Create users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id VARCHAR(36) PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    )
    """)
    
    connection.commit()
    print("Database and table created successfully")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"Error: {e}")