# User Management API Tutorial (Corrected)

This tutorial shows how to create and query users — corrected for API usage.

## Quick Start

```python
from user_management import (
    init_database, create_user, get_user, authenticate_user,
    update_user_roles, delete_user, list_all_users
)

# Initialize the user database
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])

# Create another user (password is at least 8 characters)
create_user("bob", "pass45678")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles (pass a list of roles)
update_user_roles("bob", ["editor"])

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info (check for None before accessing fields)
bob_info = get_user("bob")
if bob_info is None:
    print("Bob not found (deleted)")
else:
    print(f"Bob's info: {bob_info['username']}")
```

## Advanced Usage

```python
from user_management import init_database, create_user, list_all_users, update_user_roles

# Initialize DB (if not already initialized)
# init_database()  # call once in your app startup

# Bulk create users
users = [
    ("charlie", "pass7890", ["user"]),
    ("diana", "pass00000", ["admin"]) 
]

for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles at once (pass a list)
update_user_roles("charlie", ["moderator", "editor"])
```

Notes:
- Call `init_database()` before using the API to prevent RuntimeError.
- Provide passwords with at least 8 characters.
- Pass roles as a list of strings to `update_user_roles`.
- `get_user()` may return `None` if the user does not exist — check before accessing fields.
