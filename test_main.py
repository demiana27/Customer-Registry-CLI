import unittest
from unittest.mock import patch
from io import StringIO
import main

#to run it python -m unittest -v
class CustomerRegistryTests(unittest.TestCase):

    def setUp(self):
        main.customers.clear()

    @patch("builtins.input", side_effect=["101", "Ahmed", "01012345678", "ahmed@example.com"])
    def test_add_customer(self, mocked_input):
        main.add_customer()
        self.assertEqual(main.customers["101"], {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        })

    @patch("builtins.input", side_effect=["101", "Mona", "01112345678", "mona@example.com"])
    def test_duplicate_id_is_rejected(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.add_customer()
        self.assertIn("Customer ID already exists", output.getvalue())
        self.assertEqual(main.customers["101"]["name"], "Ahmed")

    @patch("builtins.input", side_effect=["102", "   "])
    def test_empty_name_is_rejected(self, mocked_input):
        main.add_customer()
        self.assertNotIn("102", main.customers)

    def test_view_empty_customers(self):
        output = StringIO()
        with patch("sys.stdout", output):
            main.view_customers()
        self.assertIn("No customers registered yet", output.getvalue())

    def test_view_customers_shows_details(self):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.view_customers()
        self.assertIn("Ahmed", output.getvalue())
        self.assertIn("01012345678", output.getvalue())
        self.assertIn("ahmed@example.com", output.getvalue())

    @patch("builtins.input", return_value="101")
    def test_search_existing_customer(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()
        self.assertIn("Customer Found", output.getvalue())
        self.assertIn("Ahmed", output.getvalue())

    @patch("builtins.input", return_value="999")
    def test_search_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()
        self.assertIn("Customer not found", output.getvalue())

    @patch("builtins.input", side_effect=["101", "Mona", "", "mona@example.com"])
    def test_update_customer_fields(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        main.update_customer()
        self.assertEqual(main.customers["101"], {
            "name": "Mona", "phone": "01012345678", "email": "mona@example.com"
        })

    @patch("builtins.input", side_effect=["999"])
    def test_update_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.update_customer()
        self.assertIn("Customer not found", output.getvalue())

    @patch("builtins.input", return_value="101")
    def test_delete_existing_customer(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        main.delete_customer()
        self.assertNotIn("101", main.customers)

    @patch("builtins.input", return_value="999")
    def test_delete_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.delete_customer()
        self.assertIn("Customer not found", output.getvalue())

    @patch("builtins.input", side_effect=["9", "6"])
    def test_invalid_menu_choice_then_exit(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.main()
        self.assertIn("Invalid choice", output.getvalue())
        self.assertIn("Goodbye", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
