# User Management API Tutorial (Corrected)

This corrected tutorial updates the original examples so they run with the current implementation of `user_management.py`.

## Quick Start (working example)

```python
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user

# Initialize the in-memory database before any operations
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])  # password >= 8 chars

# Create another user (use a password with at least 8 characters)
create_user("bob", "password456")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles — pass a list of roles
update_user_roles("bob", ["editor"])  # pass a list, not a single string

# Retrieve and print user info (guard against None)
user_info = get_user("alice")
if user_info:
    print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user and check the result
deleted = delete_user("bob")
if deleted:
    print("Bob deleted")
else:
    print("Bob not found")

# Safely retrieve deleted user info
bob_info = get_user("bob")
if bob_info:
    print(f"Bob's info: {bob_info['username']}")
else:
    print("Bob not found (expected after deletion)")
```

## Advanced Usage (working example)

```python
from user_management import init_database, create_user, list_all_users, update_user_roles

init_database()

# Bulk create users (ensure passwords meet the minimum length)
users = [
    ("charlie", "password789", ["user"]),
    ("diana", "password000", ["admin"]),
]

for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles at once (pass them as a list)
update_user_roles("charlie", ["moderator", "editor"])  # provide a list
```

## Notes & Mismatches

- The library requires calling `init_database()` before performing any user operations; the original README omitted this call.
- The code enforces a minimum password length of 8 characters. Update examples to use passwords meeting this requirement.
- `update_user_roles` requires a `List[str]` for the `roles` parameter — do not pass a single string or multiple positional role arguments.
- `get_user` returns `None` for missing users; guard against `None` before accessing fields.
- The `create_user` docstring mentions usernames must be alphanumeric, but the implementation does not enforce this — consider adding validation to the implementation or removing the statement from the docs.
