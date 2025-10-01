import mysql.connector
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