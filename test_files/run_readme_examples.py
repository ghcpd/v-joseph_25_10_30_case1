#!/usr/bin/env python3
"""Run README examples as-written and record any exceptions to defects.txt.
This script intentionally runs the code snippets exactly as they appear in README.md
to capture mismatches and full tracebacks.
"""
import os
import traceback
import sys

# Project root (one level up from this file)
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
# Ensure project root is on sys.path so imports like `import user_management` succeed
sys.path.insert(0, PROJECT_ROOT)

DEFECTS_PATH = os.path.join(PROJECT_ROOT, 'defects.txt')

# Ensure defects.txt starts empty for a fresh run
with open(DEFECTS_PATH, 'w', encoding='utf-8') as f:
    f.write('')


def write_defect(header: str, exc: Exception):
    with open(DEFECTS_PATH, 'a', encoding='utf-8') as f:
        f.write(f"--- {header} ---\n")
        if exc is None:
            f.write("(no exception)\n\n")
            return
        f.write(''.join(traceback.format_exception(type(exc), exc, exc.__traceback__)))
        f.write('\n')


# Import the library under test
import importlib
import user_management as um


def reset_module_state():
    """Reset the module-level database state so we can run multiple independent passes."""
    um.users_db = {}
    um._initialized = False


def run_quick_start_as_documented():
    # Run the Quick Start block exactly as shown in README.md (no explicit init_database())
    write_defect('Quick Start - section start', None)

    # 1) Create alice
    try:
        um.create_user("alice", "password123", ["admin", "user"])  # expected to succeed in README
        write_defect("create_user('alice', 'password123', ['admin','user'])", None)
    except Exception as e:
        write_defect("create_user('alice', 'password123', ['admin','user'])", e)

    # 2) Create bob with short password
    try:
        um.create_user("bob", "pass456")
        write_defect("create_user('bob', 'pass456')", None)
    except Exception as e:
        write_defect("create_user('bob', 'pass456')", e)

    # 3) Authenticate alice
    try:
        if um.authenticate_user("alice", "password123"):
            # This only prints to stdout in the README; record success here
            write_defect("authenticate_user('alice','password123')", None)
        else:
            write_defect("authenticate_user('alice','password123')", None)
    except Exception as e:
        write_defect("authenticate_user('alice','password123')", e)

    # 4) Update bob roles passing a single string
    try:
        um.update_user_roles("bob", "editor")
        write_defect("update_user_roles('bob', 'editor')", None)
    except Exception as e:
        write_defect("update_user_roles('bob', 'editor')", e)

    # 5) Retrieve alice info and print
    try:
        user_info = um.get_user("alice")
        write_defect("get_user('alice') and print", None)
    except Exception as e:
        write_defect("get_user('alice') and print", e)

    # 6) Delete bob
    try:
        um.delete_user("bob")
        write_defect("delete_user('bob')", None)
    except Exception as e:
        write_defect("delete_user('bob')", e)

    # 7) Attempt to access deleted bob's username
    try:
        bob_info = um.get_user("bob")
        # README prints bob_info['username'] without checking for None
        write_defect("get_user('bob') (expected dict in README) and access username", None)
        _ = bob_info['username']  # will raise if bob_info is None
    except Exception as e:
        write_defect("get_user('bob') and access username", e)


def run_quick_start_with_init_and_valid_inputs():
    # Reset and initialize DB so we can observe other behavior (password and roles typing)
    reset_module_state()
    try:
        um.init_database()
        write_defect('init_database()', None)
    except Exception as e:
        write_defect('init_database()', e)

    # Create alice (valid)
    try:
        um.create_user("alice", "password123", ["admin", "user"])  # valid
        write_defect("create_user('alice', 'password123', ['admin','user']) - with init", None)
    except Exception as e:
        write_defect("create_user('alice', 'password123', ['admin','user']) - with init", e)

    # Create bob with a valid password (adjusted to be >= 8 chars) to exercise update_user_roles
    try:
        um.create_user("bob", "password456")
        write_defect("create_user('bob', 'password456') - with init", None)
    except Exception as e:
        write_defect("create_user('bob', 'password456') - with init", e)

    # Update bob roles passing a single string (should raise TypeError per implementation)
    try:
        um.update_user_roles("bob", "editor")
        write_defect("update_user_roles('bob', 'editor') - with init and existing user", None)
    except Exception as e:
        write_defect("update_user_roles('bob', 'editor') - with init and existing user", e)


def run_advanced_as_documented():
    # Run the 'Advanced Usage' block exactly as documented (bulk create + incorrect update call)
    reset_module_state()
    try:
        um.init_database()
        write_defect('init_database() - advanced', None)
    except Exception as e:
        write_defect('init_database() - advanced', e)

    users = [
        ("charlie", "pass789", ["user"]),
        ("diana", "pass000", ["admin"])
    ]

    for username, password, roles in users:
        try:
            um.create_user(username, password, roles)
            write_defect(f"create_user({username!r}, {password!r}, {roles!r})", None)
        except Exception as e:
            write_defect(f"create_user({username!r}, {password!r}, {roles!r})", e)

    # List users
    try:
        all_users = um.list_all_users()
        write_defect('list_all_users()', None)
    except Exception as e:
        write_defect('list_all_users()', e)

    # Incorrect update_user_roles usage with multiple positional role args
    try:
        # README shows: update_user_roles("charlie", "moderator", "editor")
        um.update_user_roles("charlie", "moderator", "editor")
        write_defect("update_user_roles('charlie', 'moderator', 'editor')", None)
    except Exception as e:
        write_defect("update_user_roles('charlie', 'moderator', 'editor')", e)


if __name__ == '__main__':
    run_quick_start_as_documented()
    run_quick_start_with_init_and_valid_inputs()
    run_advanced_as_documented()
    print('Run complete — defects written to', DEFECTS_PATH)
