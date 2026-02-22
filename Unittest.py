# # test_calculator.py
# import unittest
# from addingnumber import add_numbers, subtract_numbers

# class TestCalculator(unittest.TestCase):
#     def test_add_numbers(self):
#         result = add_numbers(2, 3)
#         self.assertEqual(result, 5)
    
#     def test_subtract_numbers(self):
#         result = subtract_numbers(5, 2)
#         self.assertEqual(result, 3)

# if __name__ == '__main__':
#     unittest.main()

# user_manager.py





# test_user_manager.py
import unittest
from addingnumber import UserManager

class TestUserManager(unittest.TestCase):
    
    def setUp(self):
        """This runs before EACH test - creates a fresh UserManager"""
        self.user_manager = UserManager()
    
    def tearDown(self):
        """This runs after EACH test - cleanup if needed"""
        self.user_manager = None
    
    # ========== Email Validation Tests ==========
    
    def test_valid_email(self):
        """Test that valid emails are accepted"""
        valid_emails = [
            "user@example.com",
            "john.doe@company.co.uk",
            "test123@test-domain.org"
        ]
        for email in valid_emails:
            with self.subTest(email=email):
                self.assertTrue(self.user_manager.validate_email(email))
    
    def test_invalid_email(self):
        """Test that invalid emails are rejected"""
        invalid_emails = [
            "notanemail",
            "@example.com",
            "user@",
            "user @example.com",
            ""
        ]
        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(self.user_manager.validate_email(email))
    
    # ========== Password Validation Tests ==========
    
    def test_valid_password(self):
        """Test that valid passwords pass validation"""
        is_valid, message = self.user_manager.validate_password("SecurePass123")
        self.assertTrue(is_valid)
        self.assertEqual(message, "Password is valid")
    
    def test_password_too_short(self):
        """Test that short passwords are rejected"""
        is_valid, message = self.user_manager.validate_password("Short1")
        self.assertFalse(is_valid)
        self.assertIn("8 characters", message)
    
    def test_password_no_uppercase(self):
        """Test that passwords without uppercase are rejected"""
        is_valid, message = self.user_manager.validate_password("lowercase123")
        self.assertFalse(is_valid)
        self.assertIn("uppercase", message)
    
    def test_password_no_number(self):
        """Test that passwords without numbers are rejected"""
        is_valid, message = self.user_manager.validate_password("NoNumbers")
        self.assertFalse(is_valid)
        self.assertIn("number", message)
    
    # ========== Password Hashing Tests ==========
    
    def test_password_is_hashed(self):
        """Test that passwords are actually hashed"""
        password = "MyPassword123"
        hashed = self.user_manager.hash_password(password)
        
        # Hashed password should not equal original
        self.assertNotEqual(password, hashed)
        # SHA-256 hash should be 64 characters
        self.assertEqual(len(hashed), 64)
    
    def test_same_password_same_hash(self):
        """Test that same password always produces same hash"""
        password = "MyPassword123"
        hash1 = self.user_manager.hash_password(password)
        hash2 = self.user_manager.hash_password(password)
        self.assertEqual(hash1, hash2)
    
    # ========== User Registration Tests ==========
    
    def test_successful_registration(self):
        """Test complete successful user registration"""
        success, message = self.user_manager.register_user(
            "newuser@example.com",
            "SecurePass123",
            "newuser"
        )
        self.assertTrue(success)
        self.assertEqual(message, "User registered successfully")
        
        # Verify user was actually saved
        user = self.user_manager.get_user("newuser@example.com")
        self.assertIsNotNone(user)
        self.assertEqual(user['username'], "newuser")
    
    def test_duplicate_user_registration(self):
        """Test that registering same email twice fails"""
        # Register first time
        self.user_manager.register_user(
            "duplicate@example.com",
            "SecurePass123",
            "user1"
        )
        
        # Try to register again with same email
        success, message = self.user_manager.register_user(
            "duplicate@example.com",
            "AnotherPass456",
            "user2"
        )
        
        self.assertFalse(success)
        self.assertIn("already exists", message)
    
    def test_registration_with_invalid_email(self):
        """Test that registration fails with invalid email"""
        success, message = self.user_manager.register_user(
            "bademail",
            "SecurePass123",
            "username"
        )
        self.assertFalse(success)
        self.assertIn("Invalid email", message)
    
    def test_registration_with_weak_password(self):
        """Test that registration fails with weak password"""
        success, message = self.user_manager.register_user(
            "user@example.com",
            "weak",
            "username"
        )
        self.assertFalse(success)
        self.assertIn("Password", message)
    
    def test_registration_with_short_username(self):
        """Test that registration fails with short username"""
        success, message = self.user_manager.register_user(
            "user@example.com",
            "SecurePass123",
            "ab"  # Only 2 characters
        )
        self.assertFalse(success)
        self.assertIn("Username", message)
    
    def test_password_is_hashed_in_database(self):
        """Test that stored password is hashed, not plain text"""
        password = "SecurePass123"
        self.user_manager.register_user(
            "user@example.com",
            password,
            "testuser"
        )
        
        user = self.user_manager.get_user("user@example.com")
        # Password in database should NOT be the original password
        self.assertNotEqual(user['password'], password)
        # It should be the hashed version
        expected_hash = self.user_manager.hash_password(password)
        self.assertEqual(user['password'], expected_hash)


if __name__ == '__main__':
    unittest.main()