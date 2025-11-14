import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user, list_all_users

# Initialize DB
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])

# Create another user without specifying roles (short password)
create_user("bob", "pass456")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles (wrong type: string instead of list)
update_user_roles("bob", "editor")

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info
bob_info = get_user("bob")
print(f"Bob's info: {bob_info['username']}")

# Advanced: bulk create
users = [
    ("charlie", "pass789", ["user"]),
    ("diana", "pass000", ["admin"]) 
]
for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles at once (wrong signature)
update_user_roles("charlie", "moderator", "editor")

print("Completed tests with init.")