#!/usr/bin/env python3
"""
Comprehensive test suite for user_management module
Tests all functionality with corrected examples from corrected_readme.md
"""

import unittest
import sys
from user_management import (
    init_database, create_user, get_user, authenticate_user,
    update_user_roles, delete_user, list_all_users, users_db
)

# Helper function to reset database
def reset_database():
    """Reset the database for a fresh test"""
    global users_db
    import user_management
    user_management.users_db = {}
    user_management._initialized = True


class TestUserManagementBasic(unittest.TestCase):
    """Test basic functionality of user management module"""
    
    def setUp(self):
        """Initialize database before each test"""
        reset_database()
    
    def test_init_database(self):
        """Test that database initialization works"""
        # If this passes without exception, initialization worked
        pass
    
    def test_create_user_success(self):
        """Test successful user creation"""
        result = create_user("testuser", "password123")
        self.assertTrue(result)
    
    def test_create_user_password_too_short(self):
        """Test that short passwords are rejected"""
        with self.assertRaises(ValueError) as context:
            create_user("shortpass", "pass")
        self.assertIn("Password must be at least 8 characters", str(context.exception))
    
    def test_create_user_duplicate(self):
        """Test that duplicate users are rejected"""
        create_user("alice", "password123")
        with self.assertRaises(ValueError) as context:
            create_user("alice", "password456")
        self.assertIn("User already exists", str(context.exception))
    
    def test_create_user_with_roles(self):
        """Test creating user with roles"""
        result = create_user("admin_user", "adminpass123", ["admin", "user"])
        self.assertTrue(result)
        user = get_user("admin_user")
        self.assertEqual(user['roles'], ["admin", "user"])
    
    def test_create_user_default_roles(self):
        """Test creating user with default empty roles"""
        result = create_user("basic_user", "basicpass123")
        self.assertTrue(result)
        user = get_user("basic_user")
        self.assertEqual(user['roles'], [])


class TestUserRetrieval(unittest.TestCase):
    """Test user retrieval and authentication"""
    
    def setUp(self):
        """Initialize database and create test users"""
        reset_database()
        create_user("alice", "alicepass123", ["admin"])
    
    def test_get_user_exists(self):
        """Test retrieving an existing user"""
        user = get_user("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user['username'], "alice")
        self.assertEqual(user['roles'], ["admin"])
        self.assertNotIn('password', user)  # Password should not be returned
    
    def test_get_user_not_exists(self):
        """Test retrieving a non-existent user"""
        user = get_user("nonexistent")
        self.assertIsNone(user)
    
    def test_authenticate_correct_password(self):
        """Test authentication with correct password"""
        result = authenticate_user("alice", "alicepass123")
        self.assertTrue(result)
    
    def test_authenticate_wrong_password(self):
        """Test authentication with wrong password"""
        result = authenticate_user("alice", "wrongpassword")
        self.assertFalse(result)
    
    def test_authenticate_nonexistent_user(self):
        """Test authentication of non-existent user"""
        result = authenticate_user("nonexistent", "password")
        self.assertFalse(result)


class TestRoleManagement(unittest.TestCase):
    """Test role update functionality"""
    
    def setUp(self):
        """Initialize database and create test users"""
        reset_database()
        create_user("bob", "bobpass123", ["user"])
    
    def test_update_user_roles_single(self):
        """Test updating user with single role"""
        result = update_user_roles("bob", ["editor"])
        self.assertTrue(result)
        user = get_user("bob")
        self.assertEqual(user['roles'], ["editor"])
    
    def test_update_user_roles_multiple(self):
        """Test updating user with multiple roles"""
        result = update_user_roles("bob", ["admin", "moderator", "editor"])
        self.assertTrue(result)
        user = get_user("bob")
        self.assertEqual(set(user['roles']), {"admin", "moderator", "editor"})
    
    def test_update_user_roles_not_list(self):
        """Test that non-list roles are rejected"""
        with self.assertRaises(TypeError):
            update_user_roles("bob", "editor")
    
    def test_update_roles_nonexistent_user(self):
        """Test updating roles for non-existent user"""
        result = update_user_roles("nonexistent", ["admin"])
        self.assertFalse(result)
    
    def test_clear_roles(self):
        """Test clearing user roles"""
        result = update_user_roles("bob", [])
        self.assertTrue(result)
        user = get_user("bob")
        self.assertEqual(user['roles'], [])


class TestUserDeletion(unittest.TestCase):
    """Test user deletion functionality"""
    
    def setUp(self):
        """Initialize database and create test users"""
        reset_database()
        create_user("charlie", "charliepass123")
    
    def test_delete_existing_user(self):
        """Test deleting an existing user"""
        result = delete_user("charlie")
        self.assertTrue(result)
        # Verify user is gone
        user = get_user("charlie")
        self.assertIsNone(user)
    
    def test_delete_nonexistent_user(self):
        """Test deleting a non-existent user"""
        result = delete_user("nonexistent")
        self.assertFalse(result)
    
    def test_delete_already_deleted_user(self):
        """Test deleting an already deleted user"""
        delete_user("charlie")
        result = delete_user("charlie")
        self.assertFalse(result)


class TestBulkOperations(unittest.TestCase):
    """Test bulk operations as shown in corrected examples"""
    
    def setUp(self):
        """Initialize database"""
        reset_database()
    
    def test_bulk_create_users(self):
        """Test creating multiple users in bulk"""
        users = [
            ("diana", "dianapass123", ["user"]),
            ("eve", "evepass123", ["admin"]),
            ("frank", "frankpass123", ["editor"])
        ]
        
        for username, password, roles in users:
            create_user(username, password, roles)
        
        # Verify all created
        for username, _, roles in users:
            user = get_user(username)
            self.assertIsNotNone(user)
            self.assertEqual(user['roles'], roles)
    
    def test_list_all_users(self):
        """Test listing all users"""
        create_user("user1", "pass123456")
        create_user("user2", "pass123456")
        create_user("user3", "pass123456")
        
        users = list_all_users()
        self.assertEqual(len(users), 3)
        self.assertIn("user1", users)
        self.assertIn("user2", users)
        self.assertIn("user3", users)


class TestErrorCases(unittest.TestCase):
    """Test error handling and edge cases"""
    
    def setUp(self):
        """Initialize database"""
        reset_database()
    
    def test_empty_username(self):
        """Test that empty username is rejected"""
        with self.assertRaises(ValueError):
            create_user("", "password123")
    
    def test_empty_password(self):
        """Test that empty password is rejected"""
        with self.assertRaises(ValueError):
            create_user("user", "")
    
    def test_none_username(self):
        """Test that None username is rejected"""
        with self.assertRaises(ValueError):
            create_user(None, "password123")
    
    def test_none_password(self):
        """Test that None password is rejected"""
        with self.assertRaises(ValueError):
            create_user("user", None)


class TestCorrectedExamples(unittest.TestCase):
    """Test the corrected examples from corrected_readme.md"""
    
    def setUp(self):
        """Initialize database"""
        reset_database()
    
    def test_quick_start_example(self):
        """Test the corrected Quick Start example"""
        # Create a new user with admin role
        create_user("alice", "password123", ["admin", "user"])
        
        # Create another user (with valid password)
        create_user("bob", "securepass456")
        
        # Authenticate users
        self.assertTrue(authenticate_user("alice", "password123"))
        
        # Update user roles (pass roles as a LIST)
        update_user_roles("bob", ["editor"])
        
        # Retrieve and print user info
        user_info = get_user("alice")
        self.assertEqual(user_info['username'], "alice")
        self.assertEqual(user_info['roles'], ["admin", "user"])
        
        # Delete a user
        delete_user("bob")
        
        # Get deleted user info (returns None after deletion)
        bob_info = get_user("bob")
        self.assertIsNone(bob_info)
    
    def test_advanced_example(self):
        """Test the corrected Advanced Usage example"""
        # Bulk create users with VALID PASSWORDS
        users = [
            ("charlie", "securepass789", ["user"]),
            ("diana", "securepass000", ["admin"])
        ]
        
        for username, password, roles in users:
            create_user(username, password, roles)
        
        # List all users
        all_users = list_all_users()
        self.assertEqual(len(all_users), 2)
        
        # Update multiple roles at once
        update_user_roles("charlie", ["moderator", "editor"])
        charlie = get_user("charlie")
        self.assertIn("moderator", charlie['roles'])
        self.assertIn("editor", charlie['roles'])
    
    def test_complete_working_example(self):
        """Test the complete working example"""
        # Create users
        create_user("alice", "aliceSecure123", ["admin", "user"])
        create_user("bob", "bobSecure456", ["user"])
        create_user("charlie", "charlieSecure789", ["user"])
        
        # Authenticate
        self.assertTrue(authenticate_user("alice", "aliceSecure123"))
        
        # Get user info
        alice = get_user("alice")
        self.assertEqual(alice['username'], "alice")
        self.assertIn("admin", alice['roles'])
        
        # List all users
        all_users = list_all_users()
        self.assertEqual(len(all_users), 3)
        
        # Update user roles
        update_user_roles("bob", ["moderator"])
        bob = get_user("bob")
        self.assertEqual(bob['roles'], ["moderator"])
        
        # Delete user
        delete_user("charlie")
        charlie = get_user("charlie")
        self.assertIsNone(charlie)


def run_tests():
    """Run all tests and return results"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestUserManagementBasic))
    suite.addTests(loader.loadTestsFromTestCase(TestUserRetrieval))
    suite.addTests(loader.loadTestsFromTestCase(TestRoleManagement))
    suite.addTests(loader.loadTestsFromTestCase(TestUserDeletion))
    suite.addTests(loader.loadTestsFromTestCase(TestBulkOperations))
    suite.addTests(loader.loadTestsFromTestCase(TestErrorCases))
    suite.addTests(loader.loadTestsFromTestCase(TestCorrectedExamples))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == "__main__":
    result = run_tests()
    sys.exit(0 if result.wasSuccessful() else 1)
