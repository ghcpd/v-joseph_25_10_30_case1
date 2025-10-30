import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
# Test: Run README quick start examples as-is (unmodified)
from user_management import create_user, get_user, authenticate_user, update_user_roles

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])

# Create another user without specifying roles
create_user("bob", "pass456")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles
update_user_roles("bob", "editor")

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
from user_management import delete_user

delete_user("bob")

# Get deleted user info
bob_info = get_user("bob")
print(f"Bob's info: {bob_info['username']}")