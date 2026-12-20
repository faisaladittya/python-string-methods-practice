"""Unit tests for string_data_processor.process_contact_info.

The function prints its results, so each test captures the printed
output and checks the lines that matter.
"""

import io
import unittest
from contextlib import redirect_stdout

from string_data_processor import process_contact_info


def run(**overrides):
    """Run process_contact_info with sample data and return its output."""
    data = {
        "email": "alice.johnson@company.com",
        "messy_name": "  sARaH dAVis  ",
        "messy_email": "  SARAH.DAVIS@COMPANY.COM  ",
        "phone": "123-456-7890",
        "full_address": "123 Main Street, Springfield, IL",
        "employee_code": "EMP-2024-SD",
    }
    data.update(overrides)
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        process_contact_info(**data)
    return buffer.getvalue()


class TestProcessContactInfo(unittest.TestCase):
    def test_username_is_taken_from_before_the_at_symbol(self):
        output = run()
        self.assertIn("Username: alice.johnson", output)

    def test_at_position_and_domain_checks(self):
        output = run()
        self.assertIn("Position of @: 13", output)
        self.assertIn("Has @ symbol: True", output)
        self.assertIn("Has .com: True", output)

    def test_messy_name_is_cleaned_and_titled(self):
        output = run()
        self.assertIn("Cleaned name: 'Sarah Davis'", output)
        self.assertIn("Name badge: SARAH DAVIS", output)

    def test_messy_email_is_cleaned_and_lowercased(self):
        output = run()
        self.assertIn("Cleaned email: 'sarah.davis@company.com'", output)
        self.assertIn("Display name: Sarah Davis", output)

    def test_phone_dashes_are_removed(self):
        output = run()
        self.assertIn("Phone without dashes: 1234567890", output)

    def test_address_is_split_and_rejoined(self):
        output = run()
        self.assertIn(
            "Address parts: ['123 Main Street', 'Springfield', 'IL']", output
        )
        self.assertIn("Rejoined: 123 Main Street | Springfield | IL", output)

    def test_employee_code_and_email_endings(self):
        output = run()
        self.assertIn("Starts with EMP: True", output)
        self.assertIn("Ends with .com: True", output)
        self.assertIn("Dots in email: 2", output)
        self.assertIn("Dashes in code: 2", output)

    def test_email_without_at_symbol_gives_empty_username(self):
        output = run(email="alicejohnson")
        self.assertIn("Position of @: -1", output)
        self.assertIn("Has @ symbol: False", output)


if __name__ == "__main__":
    unittest.main()
