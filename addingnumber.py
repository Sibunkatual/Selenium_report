# # calculator.py
# def add_numbers(a, b):
#     return a + b

# def subtract_numbers(a, b):
#     return a - b

import re
import hashlib

class UserManager:
    def __init__(self):
        self.users_db = {}  # Simulating a database
    
    def validate_email(self, email):
        """Check if email format is valid"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_password(self, password):
        """
        Password must be:
        - At least 8 characters
        - Contains at least one uppercase letter
        - Contains at least one number
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        if not any(char.isupper() for char in password):
            return False, "Password must contain at least one uppercase letter"
        if not any(char.isdigit() for char in password):
            return False, "Password must contain at least one number"
        return True, "Password is valid"
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def user_exists(self, email):
        """Check if user already exists in database"""
        return email in self.users_db
    
    def register_user(self, email, password, username):
        """
        Main registration function that coordinates everything
        Returns: (success: bool, message: str)
        """
        # Validate email
        if not self.validate_email(email):
            return False, "Invalid email format"
        
        # Check if user already exists
        if self.user_exists(email):
            return False, "User already exists"
        
        # Validate password
        is_valid, message = self.validate_password(password)
        if not is_valid:
            return False, message
        
        # Validate username
        if not username or len(username) < 3:
            return False, "Username must be at least 3 characters"
        
        # Hash password and save user
        hashed_pw = self.hash_password(password)
        self.users_db[email] = {
            'username': username,
            'password': hashed_pw,
            'email': email
        }
        
        return True, "User registered successfully"
    
    def get_user(self, email):
        """Retrieve user from database"""
        return self.users_db.get(email)