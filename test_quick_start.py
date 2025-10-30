#!/usr/bin/env python3
"""Test Quick Start examples from README.md"""

import sys
import traceback
from user_management import create_user, get_user, authenticate_user, update_user_roles, delete_user, init_database

errors = []

def test_quick_start():
    """Test the Quick Start section examples"""
    
    # Initialize database first
    try:
        init_database()
        print("✓ Database initialized")
    except Exception as e:
        error_msg = f"Database initialization failed: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
        return
    
    # Create a new user with admin role
    try:
        create_user("alice", "password123", ["admin", "user"])
        print("✓ Created user alice")
    except Exception as e:
        error_msg = f"Failed to create alice: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Create another user without specifying roles
    try:
        create_user("bob", "pass456")
        print("✗ Created user bob (should fail: password < 8 chars)")
        errors.append("BUG: bob created with password 'pass456' (only 6 characters, minimum is 8)")
    except ValueError as e:
        if "Password must be at least 8 characters" in str(e):
            print(f"✓ Correctly rejected short password: {e}")
        else:
            print(f"✗ Unexpected error: {e}")
            errors.append(f"Unexpected error creating bob: {e}")
    except Exception as e:
        error_msg = f"Unexpected error creating bob: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Create bob with valid password
    try:
        create_user("bob", "pass456789")  # Now 9 characters
        print("✓ Created user bob with valid password")
    except Exception as e:
        error_msg = f"Failed to create bob with valid password: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Authenticate users
    try:
        if authenticate_user("alice", "password123"):
            print("✓ Alice authenticated successfully")
        else:
            error_msg = "Alice authentication failed (wrong credentials)"
            print(f"✗ {error_msg}")
            errors.append(error_msg)
    except Exception as e:
        error_msg = f"Error authenticating alice: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Update user roles - Testing if it accepts single role vs list
    try:
        # Documentation shows: update_user_roles("bob", "editor")
        # But implementation expects a list
        result = update_user_roles("bob", "editor")
        print(f"✗ update_user_roles accepted non-list argument (should require list): {result}")
        errors.append("BUG: update_user_roles accepts string instead of requiring list")
    except TypeError as e:
        print(f"✓ update_user_roles correctly rejected string: {e}")
    except Exception as e:
        error_msg = f"Unexpected error in update_user_roles: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Update user roles with correct list format
    try:
        update_user_roles("bob", ["editor"])
        print("✓ Updated bob's roles to [editor]")
    except Exception as e:
        error_msg = f"Failed to update bob's roles: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Retrieve and print user info
    try:
        user_info = get_user("alice")
        if user_info and 'username' in user_info and 'roles' in user_info:
            print(f"✓ Retrieved user: {user_info['username']}, Roles: {user_info['roles']}")
        else:
            error_msg = f"Unexpected user_info format: {user_info}"
            print(f"✗ {error_msg}")
            errors.append(error_msg)
    except Exception as e:
        error_msg = f"Failed to get alice's info: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Delete a user
    try:
        delete_user("bob")
        print("✓ Deleted user bob")
    except Exception as e:
        error_msg = f"Failed to delete bob: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    # Get deleted user info
    try:
        bob_info = get_user("bob")
        if bob_info is None:
            print("✓ get_user('bob') returned None after deletion (expected)")
        else:
            error_msg = f"get_user('bob') should return None after deletion, got: {bob_info}"
            print(f"✗ {error_msg}")
            errors.append(error_msg)
    except Exception as e:
        error_msg = f"Error getting deleted user bob's info: {str(e)}"
        print(f"✗ {error_msg}")
        errors.append(error_msg)
        traceback.print_exc()
    
    return errors

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Quick Start Examples")
    print("=" * 60)
    test_quick_start()
    print("\n" + "=" * 60)
    if errors:
        print(f"FOUND {len(errors)} DEFECTS:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
    else:
        print("All tests passed!")
    print("=" * 60)
