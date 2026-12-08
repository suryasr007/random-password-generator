"""
Author          : Surya Teja <suryateja1919@gmail.com>
Description     : Random Password Generator
Website         : https://suryasr007.github.io
"""

import string
from copy import deepcopy
from secrets import SystemRandom

_secure_random = SystemRandom()


class PasswordGenerator:
    """

    We can set properties such as

    | minlen     |   Minimum length of the password | 6\n
    | maxlen     |   Maximum length of the password | 16\n
    | minuchars  |   Minimum upper case characters required in password | 1\n
    | minlchars  |   Minimum lower case characters required in password | 1\n
    | minnumbers |   Minimum numbers required in password               | 1\n
    | minschars  |   Minimum special characters in the password         | 1\n

    Methods implemented in this class are

    generate() : Generates a password using default or custom properties.

    shuffle_password(password, length) : Shuffle the given charactes to return a password.

    non_duplicate_password(length) : Generate a non-duplicate key of given length

    """

    def __init__(
        self,
        *,
        minlen: int = 6,
        maxlen: int = 16,
        minuchars: int = 1,
        minlchars: int = 1,
        minnumbers: int = 1,
        minschars: int = 1,
        excludeuchars: str = "",
        excludelchars: str = "",
        excludenumbers: str = "",
        excludeschars: str = "",
    ) -> None:
        self.minlen = minlen
        self.maxlen = maxlen
        self.minuchars = minuchars
        self.minlchars = minlchars
        self.minnumbers = minnumbers
        self.minschars = minschars
        self.excludeuchars = excludeuchars
        self.excludelchars = excludelchars
        self.excludenumbers = excludenumbers
        self.excludeschars = excludeschars

        self.lower_chars = string.ascii_lowercase
        self.upper_chars = string.ascii_uppercase
        self.numbers_list = string.digits
        self._schars = [
            "!",
            "#",
            "$",
            "%",
            "^",
            "&",
            "*",
            "(",
            ")",
            ",",
            ".",
            "-",
            "_",
            "+",
            "=",
            "<",
            ">",
            "?",
        ]
        self._allchars = (
            list(self.lower_chars)
            + list(self.upper_chars)
            + list(self.numbers_list)
            + self._schars
        )

    def generate(self) -> str:
        """Generate a password, raising TypeError or ValueError for invalid settings."""
        for name in ("minlen", "maxlen", "minuchars", "minlchars", "minnumbers", "minschars"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} must be an integer.")
            if value < 0:
                raise ValueError(f"{name} must be non-negative.")

        for name in ("excludeuchars", "excludelchars", "excludenumbers", "excludeschars"):
            if not isinstance(getattr(self, name), str):
                raise TypeError(f"{name} must be a string.")

        if self.minlen > self.maxlen:
            raise ValueError("minlen cannot be greater than maxlen.")

        required_length = (
            self.minuchars + self.minlchars + self.minnumbers + self.minschars
        )
        if required_length > self.maxlen:
            raise ValueError("Required character counts exceed maxlen.")

        effective_minlen = max(self.minlen, required_length)

        categories = (
            ("lowercase letters", self.lower_chars, self.excludelchars, self.minlchars),
            ("uppercase letters", self.upper_chars, self.excludeuchars, self.minuchars),
            ("digits", self.numbers_list, self.excludenumbers, self.minnumbers),
            ("special characters", self._schars, self.excludeschars, self.minschars),
        )
        final_pass = []
        for label, characters, excluded, minimum in categories:
            slots = range(minimum)
            if not slots:
                continue
            pool = list(set(characters) - set(excluded))
            if not pool:
                raise ValueError(f"Required {label} are all excluded.")
            for _ in slots:
                final_pass.append(_secure_random.choice(pool))

        currentpasslen = len(final_pass)
        all_chars = list(
            set(self._allchars)
            - set(
                list(self.excludelchars)
                + list(self.excludeuchars)
                + list(self.excludenumbers)
                + list(self.excludeschars)
            )
        )

        if len(final_pass) < self.maxlen:
            randlen = _secure_random.randint(effective_minlen, self.maxlen)
            final_pass += [
                _secure_random.choice(all_chars) for i in range(randlen - currentpasslen)
            ]

        _secure_random.shuffle(final_pass)
        return "".join(final_pass)

    def shuffle_password(self, password: str, maxlen: int) -> str:
        """Return maxlen characters sampled with replacement from password."""
        if not isinstance(password, str):
            raise TypeError("password must be a string of characters to sample from.")
        if isinstance(maxlen, bool) or not isinstance(maxlen, int):
            raise TypeError("maxlen must be an integer.")
        if maxlen < 0:
            raise ValueError("maxlen must be non-negative.")
        if maxlen and not password:
            raise ValueError("password must not be empty when maxlen is positive.")

        final_pass = [_secure_random.choice(password) for _ in range(maxlen)]
        _secure_random.shuffle(final_pass)
        return "".join(final_pass)

    def non_duplicate_password(self, maxlen: int) -> str:   
        """Generate a password with no repeated characters."""
        if isinstance(maxlen, bool) or not isinstance(maxlen, int):
            raise TypeError("maxlen must be an integer.")
        if maxlen < 0:
            raise ValueError("maxlen must be non-negative.")
        limit = len(self._allchars)
        if maxlen > limit:
            raise ValueError(f"maxlen cannot exceed {limit} characters.")

        allchars = deepcopy(self._allchars)
        final_pass = []
        for _ in range(maxlen):
            character = _secure_random.choice(allchars)
            element_index = allchars.index(character)
            final_pass.append(character)
            allchars.pop(element_index)

        _secure_random.shuffle(final_pass)
        return "".join(final_pass)
