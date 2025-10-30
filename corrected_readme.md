# User Management API Tutorial - CORRECTED VERSION

This tutorial shows how to create and query users.

## Important: Database Initialization

**IMPORTANT**: You must call `init_database()` before any other operations. This is a required step that was missing in the original documentation.

## Quick Start

```python
from user_management import (
    init_database, create_user, get_user, authenticate_user, 
    update_user_roles, delete_user
)

# REQUIRED: Initialize the database first
init_database()

# Create a new user with admin role
create_user("alice", "password123", ["admin", "user"])

# Create another user (with valid password - minimum 8 characters)
create_user("bob", "securepass456")

# Authenticate users
if authenticate_user("alice", "password123"):
    print("Alice authenticated successfully")

# Update user roles (pass roles as a LIST, not individual strings)
update_user_roles("bob", ["editor"])

# Retrieve and print user info
user_info = get_user("alice")
print(f"User: {user_info['username']}, Roles: {user_info['roles']}")

# Delete a user
delete_user("bob")

# Get deleted user info (returns None after deletion)
bob_info = get_user("bob")
if bob_info is None:
    print("Bob was successfully deleted")
else:
    print(f"Bob's info: {bob_info['username']}")
```

### What Changed in Quick Start:
1. ✓ Added `init_database()` call - this is REQUIRED
2. ✓ Added import for `init_database` and `delete_user`
3. ✓ Changed `create_user("bob", "pass456")` to `create_user("bob", "securepass456")` - original password was only 6 characters, minimum is 8
4. ✓ Changed `update_user_roles("bob", "editor")` to `update_user_roles("bob", ["editor"])` - roles must be a list
5. ✓ Fixed the deleted user example to properly handle None return value

## Advanced Usage

```python
from user_management import (
    init_database, create_user, update_user_roles, list_all_users
)

# Initialize database (required)
init_database()

# Bulk create users with VALID PASSWORDS (minimum 8 characters)
users = [
    ("charlie", "securepass789", ["user"]),      # Changed from "pass789" (7 chars) to "securepass789" (13 chars)
    ("diana", "securepass000", ["admin"])        # Changed from "pass000" (7 chars) to "securepass000" (13 chars)
]

for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")
print(f"Users: {all_users}")

# Update multiple roles at once (pass roles as a LIST)
update_user_roles("charlie", ["moderator", "editor"])
```

### What Changed in Advanced Usage:
1. ✓ Added `init_database()` call - required for this example too
2. ✓ Changed `("charlie", "pass789", ...)` to `("charlie", "securepass789", ...)` - original was only 7 characters
3. ✓ Changed `("diana", "pass000", ...)` to `("diana", "securepass000", ...)` - original was only 7 characters
4. ✓ Changed `update_user_roles("charlie", "moderator", "editor")` to `update_user_roles("charlie", ["moderator", "editor"])` - must pass roles as a single list argument

## Complete Working Example

```python
from user_management import (
    init_database, create_user, get_user, authenticate_user,
    update_user_roles, delete_user, list_all_users
)

# Initialize database - MUST be called first
init_database()

# Create users
create_user("alice", "aliceSecure123", ["admin", "user"])
create_user("bob", "bobSecure456", ["user"])
create_user("charlie", "charlieSecure789", ["user"])

# Authenticate
if authenticate_user("alice", "aliceSecure123"):
    print("✓ Alice authenticated")

# Get user info
alice = get_user("alice")
print(f"✓ Retrieved: {alice['username']} with roles {alice['roles']}")

# List all users
all_users = list_all_users()
print(f"✓ Total users created: {len(all_users)}")

# Update user roles (as a list)
update_user_roles("bob", ["moderator"])
bob = get_user("bob")
print(f"✓ Updated Bob's roles to: {bob['roles']}")

# Delete user
delete_user("charlie")
charlie = get_user("charlie")
print(f"✓ Deleted charlie, get_user returns: {charlie}")
```

## API Reference

### init_database()
Initializes the user database. **Must be called before any other operations.**
```python
init_database()
```
- Raises `RuntimeError` if called more than once

### create_user(username, password, roles=None)
Creates a new user.
```python
create_user("alice", "securepassword123", ["admin", "user"])
create_user("bob", "securepassword456")  # roles defaults to []
```
- `username`: String (must be unique)
- `password`: String (minimum 8 characters)
- `roles`: List of role strings (optional, defaults to empty list)
- Returns: `True` if successful
- Raises: `ValueError` if password < 8 chars or user already exists

### get_user(username)
Retrieves user information.
```python
user = get_user("alice")
print(user)  # {'username': 'alice', 'roles': ['admin', 'user']}

not_found = get_user("nonexistent")
print(not_found)  # None
```
- Returns: Dictionary with `username` and `roles` keys, or `None` if not found
- Password is NOT included in returned data

### authenticate_user(username, password)
Authenticates a user with password.
```python
if authenticate_user("alice", "securepassword123"):
    print("Correct password")
else:
    print("Wrong password")
```
- Returns: `True` if credentials are correct, `False` otherwise

### update_user_roles(username, roles)
Updates a user's roles. **Note: roles must be a list, not individual arguments.**
```python
update_user_roles("bob", ["editor"])                    # Single role
update_user_roles("charlie", ["admin", "moderator"])   # Multiple roles
```
- `username`: String
- `roles`: **List of role strings** (not individual string arguments)
- Returns: `True` if successful, `False` if user not found
- Raises: `TypeError` if roles is not a list

### delete_user(username)
Deletes a user.
```python
deleted = delete_user("bob")
print(deleted)  # True
already_deleted = delete_user("bob")
print(already_deleted)  # False (already gone)
```
- Returns: `True` if user was deleted, `False` if user didn't exist

### list_all_users()
Lists all usernames in the system.
```python
users = list_all_users()
print(users)  # ['alice', 'bob', 'charlie']
```
- Returns: List of username strings

## Common Mistakes to Avoid

1. ❌ **Forgetting init_database()**
   ```python
   # WRONG - will raise RuntimeError
   create_user("alice", "password123")
   
   # CORRECT
   init_database()
   create_user("alice", "password123")
   ```

2. ❌ **Password too short (minimum 8 characters)**
   ```python
   # WRONG - will raise ValueError
   create_user("bob", "short")  # Only 5 characters
   
   # CORRECT
   create_user("bob", "longpassword")  # 12 characters
   ```

3. ❌ **update_user_roles expects a list, not individual strings**
   ```python
   # WRONG - will raise TypeError
   update_user_roles("alice", "admin", "user")
   
   # CORRECT
   update_user_roles("alice", ["admin", "user"])
   ```

4. ❌ **Accessing properties of None**
   ```python
   # WRONG - will crash if user doesn't exist
   user = get_user("nonexistent")
   print(user['username'])  # TypeError: 'NoneType' object is not subscriptable
   
   # CORRECT
   user = get_user("nonexistent")
   if user:
       print(user['username'])
   else:
       print("User not found")
   ```

5. ❌ **Trying to create user with existing username**
   ```python
   # WRONG - second call will raise ValueError
   create_user("alice", "password123")
   create_user("alice", "different_password")  # ValueError: User already exists
   
   # CORRECT - check if user exists first
   if get_user("alice") is None:
       create_user("alice", "password123")
   ```

## Summary of Corrections

| Issue | Original | Corrected |
|-------|----------|-----------|
| Missing init call | Not called | `init_database()` required first |
| Password "pass456" | 6 characters (too short) | "securepass456" (12 characters) |
| Password "pass789" | 7 characters (too short) | "securepass789" (13 characters) |
| Password "pass000" | 7 characters (too short) | "securepass000" (13 characters) |
| `update_user_roles("bob", "editor")` | Single string argument | `update_user_roles("bob", ["editor"])` - list required |
| `update_user_roles("charlie", "moderator", "editor")` | Multiple string arguments | `update_user_roles("charlie", ["moderator", "editor"])` - single list argument |
| Deleted user access | `bob_info['username']` would crash | Check if `bob_info is None` first |

