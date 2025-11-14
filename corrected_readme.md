# User Management API Tutorial (Corrected)

This corrected tutorial includes the missing initialization step and uses the library's expected argument types.

## Quick Start (working)

```python
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user

# Initialize the database before any operations
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])

# Create another user without specifying roles
create_user("bob", "pass45678")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles (pass a list)
update_user_roles("bob", ["editor"])

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info
bob_info = get_user("bob")
print(f"Bob's info: {bob_info}")  # None expected after deletion
```

## Advanced Usage (working)

```python
from user_management import list_all_users, create_user, update_user_roles

# Bulk create users
users = [
    ("charlie", "pass78901", ["user"]),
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
- The library requires calling `init_database()` before other operations.
- `update_user_roles` expects a list of roles. Pass a list even for a single role.
