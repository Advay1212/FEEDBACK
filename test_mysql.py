import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

# Test different password combinations
passwords = ['', 'root', 'Welcome1', 'password', 'admin']

for pwd in passwords:
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=pwd,
            port=3306
        )
        print(f"SUCCESS: Connected with password: '{pwd}'")
        
        # Create database
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS feedback_db")
        print("Database 'feedback_db' created successfully!")
        
        cursor.close()
        connection.close()
        break
        
    except Exception as e:
        print(f"Failed with password '{pwd}': {str(e)[:50]}...")
        continue
else:
    print("All password attempts failed. MySQL may not be running or needs setup.")