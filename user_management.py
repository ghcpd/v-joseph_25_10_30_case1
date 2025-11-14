from typing import List, Optional, Dict, Any
import re

users_db = {}
_initialized = False

def init_database():
    """Initialize user database. Must be called before any operations."""
    global users_db, _initialized
    if _initialized:
        raise RuntimeError("Database already initialized")
    users_db = {}
    _initialized = True

def create_user(username: str, password: str, roles: Optional[List[str]] = None):
    """Create a new user.
    
    Args:
        username: The username (must be alphanumeric)
        password: The password (minimum 8 characters)
        roles: List of role strings (optional)
    
    Returns:
        bool: True if user created successfully
    """
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    if not username or not password:
        raise ValueError("Username and password required")

    # Enforce alphanumeric usernames
    if not re.match(r"^[A-Za-z0-9]+$", username):
        raise ValueError("Username must be alphanumeric")
    
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    
    if username in users_db:
        raise ValueError("User already exists")
    
    users_db[username] = {"password": password, "roles": roles if roles else []}
    return True

def get_user(username: str) -> Optional[Dict[str, Any]]:
    """Return user info dict or None.
    
    Args:
        username: The username to retrieve
    
    Returns:
        dict: User information including username and roles (password excluded)
    """
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    user = users_db.get(username)
    if user:
        return {
            'username': username,
            'roles': user['roles']
        }
    return None

def authenticate_user(username: str, password: str) -> bool:
    """Authenticate a user with username and password."""
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    user = users_db.get(username)
    return user is not None and user['password'] == password

def update_user_roles(username: str, *roles) -> bool:
    """Update user roles. Accepts either a single list or multiple role arguments.
    
    Examples:
        update_user_roles('bob', ['admin'])
        update_user_roles('bob', 'admin', 'editor')
    """
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    if username not in users_db:
        return False
    
    # If a single argument is provided and it's a list, use it
    if len(roles) == 1 and isinstance(roles[0], list):
        roles_list = roles[0]
    else:
        roles_list = list(roles)
    
    if not isinstance(roles_list, list):
        raise TypeError("Roles must be a list or sequence of strings")
    
    users_db[username]['roles'] = roles_list
    return True

def delete_user(username: str) -> bool:
    """Delete a user.
    
    Args:
        username: The username to delete
    
    Returns:
        bool: True if deleted successfully
    """
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    if username in users_db:
        del users_db[username]
        return True
    return False

def list_all_users() -> List[str]:
    """List all usernames in the system."""
    if not _initialized:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    return list(users_db.keys())