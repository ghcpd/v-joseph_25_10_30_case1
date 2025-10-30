import os
import unittest
import user_management as um


def reset_module_state():
    um.users_db = {}
    um._initialized = False


class CorrectedExamplesTest(unittest.TestCase):
    def setUp(self):
        reset_module_state()
        um.init_database()

    def test_quick_start_corrected(self):
        # Create users with valid passwords
        self.assertTrue(um.create_user('alice', 'password123', ['admin', 'user']))
        self.assertTrue(um.create_user('bob', 'password456', []))

        # Authenticate
        self.assertTrue(um.authenticate_user('alice', 'password123'))

        # Update roles with a list
        self.assertTrue(um.update_user_roles('bob', ['editor']))

        # Retrieve alice info
        alice = um.get_user('alice')
        self.assertIsNotNone(alice)
        self.assertEqual(alice['username'], 'alice')

        # Delete bob and ensure get_user returns None
        self.assertTrue(um.delete_user('bob'))
        self.assertIsNone(um.get_user('bob'))

    def test_advanced_corrected(self):
        # Bulk create with valid passwords
        users = [
            ('charlie', 'password789', ['user']),
            ('diana', 'password000', ['admin'])
        ]

        for username, password, roles in users:
            self.assertTrue(um.create_user(username, password, roles))

        # List users
        all_users = um.list_all_users()
        self.assertGreaterEqual(len(all_users), 2)

        # Update multiple roles with a list
        self.assertTrue(um.update_user_roles('charlie', ['moderator', 'editor']))


if __name__ == '__main__':
    unittest.main()
