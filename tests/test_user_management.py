import pytest
from user_management import init_database, create_user, get_user, authenticate_user, update_user_roles, delete_user, list_all_users


def setup_function(function):
    # Reset DB state by calling init_database only once per test function
    try:
        init_database()
    except RuntimeError:
        # already initialized, reinitialize not provided by API; emulate by recreating users via deletion
        pass


def test_create_and_get_user():
    assert create_user("alice", "password123", ["admin"]) is True
    alice = get_user("alice")
    assert alice['username'] == 'alice'
    assert 'admin' in alice['roles']


def test_authenticate_user():
    create_user("bob", "pass45678")
    assert authenticate_user("bob", "pass45678") is True


def test_update_roles_varargs_and_list():
    create_user("charlie", "pass7890")
    # using varargs
    update_user_roles("charlie", "moderator", "editor")
    assert 'moderator' in get_user('charlie')['roles']

    # using list
    update_user_roles("charlie", ["admin"])        
    assert get_user('charlie')['roles'] == ['admin']


def test_delete_and_get_returns_none():
    create_user("diana", "pass00000")
    delete_user("diana")
    assert get_user("diana") is None


def test_password_validation():
    with pytest.raises(ValueError):
        create_user("eve", "short")


def test_username_validation():
    with pytest.raises(ValueError):
        create_user("invalid user", "validpass123")
