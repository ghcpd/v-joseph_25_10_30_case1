import pytest
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user, list_all_users


def setup_function():
    # Initialize a fresh database for each test
    try:
        init_database()
    except RuntimeError:
        # If already initialized in same process, ignore
        pass


def test_create_and_get_user():
    assert create_user("testuser", "strongpass1", ["user"]) is True
    u = get_user("testuser")
    assert u["username"] == "testuser"
    assert "user" in u["roles"]


def test_authenticate_user():
    create_user("authuser", "securepass1", ["user"])
    assert authenticate_user("authuser", "securepass1") is True
    assert not authenticate_user("authuser", "wrong")


def test_update_roles_and_delete():
    create_user("roleuser", "rolepass1", [])
    assert update_user_roles("roleuser", ["editor"]) is True
    u = get_user("roleuser")
    assert "editor" in u["roles"]
    assert delete_user("roleuser") is True
    assert get_user("roleuser") is None


def test_list_all_users():
    create_user("u1", "pass12345", [])
    create_user("u2", "pass23456", [])
    users = list_all_users()
    assert "u1" in users and "u2" in users
