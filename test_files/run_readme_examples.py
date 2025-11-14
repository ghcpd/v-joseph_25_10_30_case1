# This script replicates the examples from README.md exactly (unmodified) to capture runtime errors
import traceback
import os, sys
# Ensure project root is on sys.path so we can import user_management
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from user_management import create_user, get_user, authenticate_user, update_user_roles, delete_user

print('Starting README example run (uninitialized DB, should fail)')
try:
    # This matches README: doesn't call init_database
    create_user("alice", "password123", ["admin", "user"])  # missing init_database
except Exception:
    traceback.print_exc()

print('\nCreating bob with too short password (should raise ValueError)')
try:
    # Initialize db now to test password length validation
    from user_management import init_database
    init_database()
    create_user("bob", "pass456")  # too short per implementation
except Exception:
    traceback.print_exc()

print('\nExample that prints bob_info after deletion (should result in TypeError because get_user returns None)')
try:
    # Create bob with a valid password then delete him and access field
    create_user("bob", "pass45678")
    delete_user("bob")
    bob_info = get_user("bob")
    print(bob_info['username'])
except Exception:
    traceback.print_exc()
