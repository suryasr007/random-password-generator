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

    def test_generate_validates_numeric_settings(self):
        settings = ("minlen", "maxlen", "minuchars", "minlchars", "minnumbers", "minschars")
        invalid_values = ((True, TypeError), (1.5, TypeError), ("1", TypeError), (-1, ValueError))
        for name in settings:
            for value, error in invalid_values:
                with self.subTest(setting=name, value=value):
                    pg = PasswordGenerator()
                    setattr(pg, name, value)
                    with self.assertRaisesRegex(error, name):
                        pg.generate()

    def test_generate_rejects_non_string_exclusions(self):
        for name in ("excludeuchars", "excludelchars", "excludenumbers", "excludeschars"):
            with self.subTest(setting=name):
                pg = PasswordGenerator(**{name: ["A"]})
                with self.assertRaisesRegex(TypeError, name):
                    pg.generate()

    def test_generate_rejects_minlen_above_maxlen(self):
        pg = PasswordGenerator(minlen=7, maxlen=6)
        with self.assertRaisesRegex(ValueError, "minlen.*maxlen"):
            pg.generate()

    def test_generate_allows_zero_length_when_no_characters_are_required(self):
        pg = PasswordGenerator(
            minlen=0, maxlen=0, minuchars=0, minlchars=0, minnumbers=0, minschars=0
        )
        self.assertEqual(pg.generate(), "")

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

    def test_shuffle_password_rejects_invalid_length(self):
        pg = PasswordGenerator()
        for length, error in ((-1, ValueError), (1.5, TypeError), ("2", TypeError), (True, TypeError)):
            with self.subTest(length=length), self.assertRaisesRegex(error, "maxlen"):
                pg.shuffle_password("ab", length)

    def test_shuffle_password_rejects_non_string_characters(self):
        pg = PasswordGenerator()
        for characters in (None, ["a", "b"], b"ab"):
            with self.subTest(characters=characters), self.assertRaisesRegex(
                TypeError, "password.*string"
            ):
                pg.shuffle_password(characters, 2)

    def test_shuffle_password_rejects_empty_characters_for_positive_length(self):
        pg = PasswordGenerator()
        with self.assertRaisesRegex(ValueError, "password.*empty"):
            pg.shuffle_password("", 1)

    def test_shuffle_password_allows_zero_length(self):
        pg = PasswordGenerator()
        self.assertEqual(pg.shuffle_password("ab", 0), "")
        self.assertEqual(pg.shuffle_password("", 0), "")

    def test_non_duplicate_password(self):
        pg = PasswordGenerator()
        password = pg.non_duplicate_password(20)
        self.assertEqual(len(password), 20)
        self.assertEqual(len(set(password)), 20)

    def test_non_duplicate_password_accepts_maximum_length(self):
        pg = PasswordGenerator()
        password = pg.non_duplicate_password(80)
        self.assertEqual(len(password), 80)
        self.assertEqual(len(set(password)), 80)

    def test_non_duplicate_password_reports_maximum_length(self):
        pg = PasswordGenerator()
        with self.assertRaisesRegex(ValueError, "maxlen cannot exceed 80 characters"):
            pg.non_duplicate_password(81)
    def test_non_duplicate_password_rejects_invalid_length(self):
        pg = PasswordGenerator()
        for length, error in ((-1, ValueError), (1.5, TypeError), ("2", TypeError), (True, TypeError)):
            with self.subTest(length=length), self.assertRaisesRegex(error, "maxlen"):
                pg.non_duplicate_password(length)


if __name__ == '__main__':
    unittest.main()
