# User Management API Tutorial (Corrected)

This corrected tutorial updates examples to match the implementation and make them runnable.

## Quick Start

```python
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user

# Initialize database
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])  # password at least 8 chars

# Create another user without specifying roles
create_user("bob", "pass45678")  # password must be 8+ chars

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles using varargs
update_user_roles("bob", "editor")

# Retrieve and print user info
user_info = get_user("alice")
if user_info:
    print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info
bob_info = get_user("bob")
print(f"Bob's info: {bob_info}")  # None after deletion
```

## Advanced Usage

```python
from user_management import init_database, create_user, list_all_users, update_user_roles

# Initialize database
init_database()

# Bulk create users (roles can be a list)
users = [
    ("charlie", "pass7890", ["user"]),
    ("diana", "pass00000", ["admin"]) 
]

for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles using varargs
update_user_roles("charlie", "moderator", "editor")
# or with a list
update_user_roles("diana", ["admin", "auditor"]) 
```