import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
from app.utils.logs_utils import app_logger

# Load environment variables
load_dotenv()

class DatabaseConfig:
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'localhost')
        self.database = os.getenv('DB_NAME', 'feedback_db')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', '')
        self.port = int(os.getenv('DB_PORT', 3306))

    def get_connection(self):
        try:
            connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            return connection
        except Error as e:
            app_logger.error(f"Error connecting to MySQL: {e}")
            raise

    def create_tables(self):
        connection = None
        cursor = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            # Create users table
            create_users_table = """
            CREATE TABLE IF NOT EXISTS users (
                id VARCHAR(36) PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
<<<<<<< HEAD
                password_hash VARCHAR(128) NOT NULL,
=======
                password_hash VARCHAR(255) NOT NULL,
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
            """
            cursor.execute(create_users_table)
<<<<<<< HEAD
            
            # Create feedback table
            create_feedback_table = """
            CREATE TABLE IF NOT EXISTS feedback (
                id VARCHAR(36) PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                email VARCHAR(100) NOT NULL,
                message TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            cursor.execute(create_feedback_table)
            
            connection.commit()
            app_logger.info("Database tables created successfully")
=======
            connection.commit()
            app_logger.info("Users table created successfully")
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
            
        except Error as e:
            app_logger.error(f"Error creating tables: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

db_config = DatabaseConfig()