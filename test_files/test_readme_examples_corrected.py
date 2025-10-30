import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from user_management import (
    init_database, create_user, get_user, authenticate_user,
    update_user_roles, delete_user, list_all_users
)

# Initialize the user database
init_database()

# Create users
create_user("alice", "password123", ["admin", "user"])
create_user("bob", "pass45678")

# Authenticate
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update roles
update_user_roles("bob", ["editor"])

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info
bob_info = get_user("bob")
if bob_info is None:
    print("Bob not found (deleted)")
else:
    print(f"Bob's info: {bob_info['username']}")

# Advanced: bulk create and list
users = [
    ("charlie", "pass7890", ["user"]),
    ("diana", "pass00000", ["admin"]) 
]

for username, password, roles in users:
    create_user(username, password, roles)

all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles at once
update_user_roles("charlie", ["moderator", "editor"]) 
print("Corrected examples ran successfully.")