from mysql.connector import Error
from app.config.database import db_config
from app.utils.logs_utils import app_logger
<<<<<<< HEAD
import uuid
import hashlib
import secrets
from typing import Optional, List, Dict

class UserDAO:
    @staticmethod
    def hash_password(password: str) -> str:
        # Generate a random salt
        salt = secrets.token_hex(32)
        # Hash password with salt using SHA-256
        password_hash = hashlib.sha256((password + salt).encode('utf-8')).hexdigest()
        # Return salt + hash combined
        return salt + password_hash
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        # Extract salt (first 64 characters) and hash (remaining)
        if len(hashed_password) < 64:
            return False
        salt = hashed_password[:64]
        stored_hash = hashed_password[64:]
        # Hash the plain password with the extracted salt
        password_hash = hashlib.sha256((plain_password + salt).encode('utf-8')).hexdigest()
        # Compare hashes
        return password_hash == stored_hash
=======
from passlib.context import CryptContext
import uuid
from typing import Optional, List, Dict

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserDAO:
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
    
    @staticmethod
    def create_user(name: str, email: str, password: str) -> Optional[Dict]:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            user_id = str(uuid.uuid4())
            password_hash = UserDAO.hash_password(password)
            
            query = """
            INSERT INTO users (id, name, email, password_hash)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (user_id, name, email, password_hash))
            connection.commit()
            
            return UserDAO.get_user_by_id(user_id)
            
        except Error as e:
            app_logger.error(f"Error creating user: {e}")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
    
    @staticmethod
    def get_user_by_id(user_id: str) -> Optional[Dict]:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            query = "SELECT id, name, email, created_at, updated_at FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            return cursor.fetchone()
            
        except Error as e:
            app_logger.error(f"Error getting user by ID: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
    
    @staticmethod
    def get_user_by_email(email: str) -> Optional[Dict]:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            query = "SELECT * FROM users WHERE email = %s"
            cursor.execute(query, (email,))
            return cursor.fetchone()
            
        except Error as e:
            app_logger.error(f"Error getting user by email: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
    
    @staticmethod
    def get_all_users() -> List[Dict]:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            query = "SELECT id, name, email, created_at, updated_at FROM users"
            cursor.execute(query)
            return cursor.fetchall()
            
        except Error as e:
            app_logger.error(f"Error getting all users: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
    
    @staticmethod
    def update_user(user_id: str, name: str = None, email: str = None) -> Optional[Dict]:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            updates = []
            params = []
            
            if name:
                updates.append("name = %s")
                params.append(name)
            if email:
                updates.append("email = %s")
                params.append(email)
            
            if not updates:
                return UserDAO.get_user_by_id(user_id)
            
            params.append(user_id)
            query = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
            cursor.execute(query, params)
            connection.commit()
            
            return UserDAO.get_user_by_id(user_id)
            
        except Error as e:
            app_logger.error(f"Error updating user: {e}")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
    
    @staticmethod
    def delete_user(user_id: str) -> bool:
        connection = None
        cursor = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            
            query = "DELETE FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            connection.commit()
            
            return cursor.rowcount > 0
            
        except Error as e:
            app_logger.error(f"Error deleting user: {e}")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()