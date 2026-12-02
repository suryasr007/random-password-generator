"""
Test Cases for random password generator
"""

import unittest
from password_generator import PasswordGenerator

class TestRPG(unittest.TestCase):

    def test_generate(self):
        """Test generate() without specifying any attribute"""
        pg = PasswordGenerator()
        self.assertTrue(6 <= len(pg.generate()) <= 16)

    def test_generate_with_different_length(self):
        """Test generate() for fixed length"""
        pg = PasswordGenerator()
        length = 16
        pg.minlen = length
        pg.maxlen = length
        self.assertEqual(len(pg.generate()), length)
    
    def test_generate_with_constructor_settings(self):
        pg = PasswordGenerator(
            minlen=14,
            maxlen=14,
            minuchars=2,
            minlchars=3,
            minnumbers=4,
            minschars=5,
            excludeuchars="IO",
            excludelchars="lo",
            excludenumbers="01",
            excludeschars="!?",
        )

        password = pg.generate()

        self.assertEqual(len(password), 14)
        self.assertEqual(sum(char.isupper() for char in password), 2)
        self.assertEqual(sum(char.islower() for char in password), 3)
        self.assertEqual(sum(char.isdigit() for char in password), 4)
        self.assertEqual(sum(not char.isalnum() for char in password), 5)
        self.assertTrue(set(password).isdisjoint("IOlo01!?"))

    def test_generate_rejects_required_counts_above_maxlen(self):
        pg = PasswordGenerator(maxlen=6, minuchars=4)

        with self.assertRaisesRegex(ValueError, 'maxlen'):
            pg.generate()

        self.assertEqual(pg.minlen, 6)

    def test_generate_accepts_required_counts_equal_to_maxlen(self):
        pg = PasswordGenerator()
        pg.minlen = 6
        pg.maxlen = 7
        pg.minuchars = 4

        password = pg.generate()

        self.assertEqual(len(password), 7)
        self.assertEqual(sum(char.isupper() for char in password), 4)
        self.assertEqual(pg.minlen, 6)

    def test_exclude_chars(self):
        """Test generate() for excluding chars"""
        pg = PasswordGenerator()
        pg.excludeuchars="A"
        self.assertNotIn("A",pg.generate())

    def test_generate_rejects_empty_required_category(self):
        pg = PasswordGenerator()
        categories = (
            ("lowercase letters", "excludelchars", pg.lower_chars),
            ("uppercase letters", "excludeuchars", pg.upper_chars),
            ("digits", "excludenumbers", pg.numbers_list),
            ("special characters", "excludeschars", "".join(pg._schars)),
        )
        for label, setting, characters in categories:
            with self.subTest(category=label):
                generator = PasswordGenerator(**{setting: characters})
                with self.assertRaisesRegex(ValueError, label):
                    generator.generate()

    def test_generate_allows_empty_optional_category(self):
        pg = PasswordGenerator(minlchars=0)
        pg.excludelchars = pg.lower_chars

        password = pg.generate()

        self.assertTrue(6 <= len(password) <= 16)
        self.assertFalse(any(char.islower() for char in password))

    def test_shuffle_password(self):
        pg = PasswordGenerator()
        password = pg.shuffle_password('ab', 20)
        self.assertEqual(len(password), 20)
        self.assertTrue(set(password) <= set('ab'))

    def test_non_duplicate_password(self):
        pg = PasswordGenerator()
        password = pg.non_duplicate_password(20)
        self.assertEqual(len(password), 20)
        self.assertEqual(len(set(password)), 20)


if __name__ == '__main__':
    unittest.main()
