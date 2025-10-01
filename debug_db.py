from app.config.database import db_config
from app.dao.user_dao import UserDAO
import traceback

try:
    # Test database connection
    print("Testing database connection...")
    connection = db_config.get_connection()
    print("✓ Database connection successful")
    
    # Create tables
    print("Creating tables...")
    db_config.create_tables()
    print("✓ Tables created successfully")
    
    # Test user creation
    print("Testing user creation...")
    user_data = UserDAO.create_user("Test User", "test@example.com", "password123")
    if user_data:
        print(f"✓ User created: {user_data}")
    else:
        print("✗ Failed to create user")
        
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()