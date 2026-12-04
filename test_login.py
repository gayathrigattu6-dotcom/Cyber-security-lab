
import unittest
from login_control_v2 import LoginController


class TestLoginControl(unittest.TestCase):

    def setUp(self):
        self.system = LoginController(
            {"admin": "admin123"}
        )

    def test_successful_login(self):
        result = self.system.login(
            "admin", "admin123"
        )
        self.assertTrue(result)

    def test_failed_login(self):
        result = self.system.login(
            "admin", "wrongpassword"
        )
        self.assertFalse(result)

    def test_account_lockout(self):
        for _ in range(5):
            self.system.login(
                "admin", "wrongpassword"
            )

        result = self.system.login(
            "admin", "admin123"
        )
        self.assertFalse(result)

    def test_unknown_user(self):
        result = self.system.login(
            "unknown", "password"
        )
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
