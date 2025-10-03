import sqlite3
import os
from app.utils.logs_utils import app_logger

class SQLiteConfig:
    def __init__(self):
        self.db_path = os.path.join(os.getcwd(), 'feedback.db')

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def create_tables(self):
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
            
            connection.commit()
            app_logger.info("SQLite users table created successfully")
            
        except Exception as e:
            app_logger.error(f"Error creating SQLite tables: {e}")
            raise
        finally:
            connection.close()

sqlite_config = SQLiteConfig()