#!/usr/bin/env python3
"""Test Advanced Usage examples from README.md"""

import sys
import traceback
from user_management import (
    create_user, update_user_roles, list_all_users, 
    init_database, delete_user
)

errors = []

def test_advanced_usage():
    """Test the Advanced Usage section examples"""
    
    # Initialize fresh database
    try:
        init_database()
        print("✓ Database initialized for advanced tests")
    except Exception as e:
        error_msg = f"Database initialization failed: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
        return
    
    # Bulk create users
    users_to_create = [
        ("charlie", "pass789pass", ["user"]),  # Fixed: pass789 is only 7 chars, need 8+
        ("diana", "pass000pass", ["admin"])     # Fixed: pass000 is only 7 chars, need 8+
    ]
    
    print("\nAttempting to create users with original passwords from docs:")
    print("Original: ('charlie', 'pass789', ['user'])")
    print("Original: ('diana', 'pass000', ['admin'])")
    
    try:
        create_user("charlie", "pass789", ["user"])
        print("✗ Created charlie with 'pass789' (only 7 characters!)")
        errors.append("BUG in README: 'pass789' is only 7 characters, needs 8+")
    except ValueError as e:
        print(f"✓ Correctly rejected short password for charlie: {e}")
    
    try:
        create_user("diana", "pass000", ["admin"])
        print("✗ Created diana with 'pass000' (only 7 characters!)")
        errors.append("BUG in README: 'pass000' is only 7 characters, needs 8+")
    except ValueError as e:
        print(f"✓ Correctly rejected short password for diana: {e}")
    
    # Create with corrected passwords
    for username, password, roles in users_to_create:
        try:
            create_user(username, password, roles)
            print(f"✓ Created user {username} with valid password")
        except Exception as e:
            error_msg = f"Failed to create {username}: {str(e)}"
            print(f"✗ {error_msg}")
            errors.append(error_msg)
            traceback.print_exc()
    
    # List all users
    try:
        all_users = list_all_users()
        print(f"✓ Listed all users: Total users: {len(all_users)}")
        print(f"  Users: {all_users}")
    except Exception as e:
        error_msg = f"Failed to list all users: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Update multiple roles at once - Testing the documented syntax
    print("\nTesting documented syntax: update_user_roles('charlie', 'moderator', 'editor')")
    try:
        # Documentation shows: update_user_roles("charlie", "moderator", "editor")
        # But implementation signature is: update_user_roles(username, roles: List[str])
        result = update_user_roles("charlie", "moderator", "editor")
        print(f"✗ update_user_roles accepted multiple string arguments: {result}")
        errors.append("BUG: Documentation shows update_user_roles('charlie', 'moderator', 'editor') but implementation expects ('charlie', ['moderator', 'editor'])")
    except TypeError as e:
        print(f"✓ Function rejected multiple string arguments (requires list): {e}")
        print("  Attempting correct syntax: update_user_roles('charlie', ['moderator', 'editor'])")
        try:
            result = update_user_roles("charlie", ["moderator", "editor"])
            print(f"✓ Successfully updated with list: {result}")
        except Exception as e2:
            error_msg = f"Failed to update roles with list: {str(e2)}"
            print(f"✗ {error_msg}")
            errors.append(error_msg)
    except Exception as e:
        error_msg = f"Unexpected error in update_user_roles: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    return errors

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Advanced Usage Examples")
    print("=" * 60)
    test_advanced_usage()
    print("\n" + "=" * 60)
    if errors:
        print(f"FOUND {len(errors)} DEFECTS:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
    else:
        print("All tests passed!")
    print("=" * 60)
