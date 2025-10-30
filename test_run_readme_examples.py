from user_management import *

# Follow README quick start sequence
try:
    # Intentionally not calling init_database() to see behavior as README doesn't mention it
    create_user("alice", "password123", ["admin", "user"])
    print('create_user alice OK')
except Exception as e:
    print('create_user alice ERROR:', type(e).__name__, e)

try:
    create_user("bob", "pass456")
    print('create_user bob OK')
except Exception as e:
    print('create_user bob ERROR:', type(e).__name__, e)

try:
    if authenticate_user("alice", "password123"):
        print("Alice authenticated successfully")
    else:
        print("Alice authentication failed")
except Exception as e:
    print('authenticate_user ERROR:', type(e).__name__, e)

try:
    update_user_roles("bob", "editor")
    print('update_user_roles bob OK')
except Exception as e:
    print('update_user_roles bob ERROR:', type(e).__name__, e)

try:
    user_info = get_user("alice")
    print(f"User: {user_info['username']}, Roles: {user_info['roles']}")
except Exception as e:
    print('get_user alice ERROR:', type(e).__name__, e)

try:
    delete_user("bob")
    print('delete_user bob OK')
except Exception as e:
    print('delete_user bob ERROR:', type(e).__name__, e)

try:
    bob_info = get_user("bob")
    print(f"Bob's info: {bob_info['username']}")
except Exception as e:
    print("get_user bob ERROR:", type(e).__name__, e)

# Advanced usage
try:
    users = [
        ("charlie", "pass789", ["user"]),
        ("diana", "pass000", ["admin"])
    ]
    for username, password, roles in users:
        create_user(username, password, roles)
    print('bulk create OK')
except Exception as e:
    print('bulk create ERROR:', type(e).__name__, e)

try:
    all_users = list_all_users()
    print(f"Total users: {len(all_users)}")
except Exception as e:
    print('list_all_users ERROR:', type(e).__name__, e)

try:
    update_user_roles("charlie", "moderator", "editor")
    print('update multiple roles OK')
except Exception as e:
    print('update multiple roles ERROR:', type(e).__name__, e)
