import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
# Test: Advanced Usage examples unmodified
from user_management import create_user, list_all_users, update_user_roles

# Bulk create users
users = [
    ("charlie", "pass789", ["user"]),
    ("diana", "pass000", ["admin"]) 
]

for username, password, roles in users:
    create_user(username, password, roles)

# List all users
all_users = list_all_users()
print(f"Total users: {len(all_users)}")

# Update multiple roles at once
update_user_roles("charlie", "moderator", "editor")

print("Advanced script completed.")