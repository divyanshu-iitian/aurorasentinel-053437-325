import unittest
from utils.helpers import is_valid_email, format_phone_number

class TestHelpers(unittest.TestCase):

    def test_is_valid_email(self):
        valid_emails = [
            "example@example.com",
            "test.test@subdomain.example.org",
            "user+tag@domain.co.uk"
        ]
        invalid_emails = [
            "invalid",
            "@missinglocalpart", 
            "missingatsign.com",
            "local@.missingdomain",
            "local@domain..tld"
        ]

        for email in valid_emails:
            self.assertTrue(is_valid_email(email))

        for email in invalid_emails:
            self.assertFalse(is_valid_email(email))

    def test_format_phone_number(self):
        phone_numbers = [
            ("123-456-7890", "123 456 7890"),
            ("(123) 456-7890", "123 456 7890"),
            ("123.456.7890", "123 456 7890"),
            ("1234567890", "123 456 7890")
        ]

        for input_num, expected_output in phone_numbers:
            self.assertEqual(format_phone_number(input_num), expected_output)

if __name__ == '__main__':
    unittest.main()