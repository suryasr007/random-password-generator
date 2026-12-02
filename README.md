# Random password Generator
[![PyPI version](https://img.shields.io/badge/PYPI-V%202.2.0-blue.svg)](https://pypi.org/project/random-password-generator)


#### A minimal and custom random password generator.
 * No dependencies.
 * Character selection, length selection, and shuffling use the operating system's cryptographically secure random source.
 * Generate a simple password of default length 6-16.
 * Generate a password with custom properties.
 * Generate a password from given characters.
 * Generate Non Duplicate Password.


### [NOTICE] API and WEB versions are now moved to https://github.com/suryasr007/rpg-web

## Python compatibility

Version 3 requires Python 3.6 or newer. If you're using Python 3.5, install version 2.2.0:

```bash
python -m pip install random-password-generator==2.2.0
```

On Python 3.5, version 2.2.0 uses a non-cryptographic random number generator. Use version 3 on a newer Python for security-sensitive passwords.

## Usage
 * Install the package.
 * Import the package.
 * Create an instance, optionally passing configuration as keyword arguments.
 * Generate the password (Default length of password 6-16 unless specified via properties).

``` bash
  pip install random-password-generator
```

``` python
  from password_generator import PasswordGenerator

  pwo = PasswordGenerator()
  pwo.generate()
```


## Configuration

Starting with version 3, you can pass any of the settings below as optional keyword arguments to `PasswordGenerator()`. Omitted settings keep their defaults, and you can still change the attributes after creating an instance. `generate()` validates the settings when called.

| property   |                          Description                 | Default |
| ---------- |------------------------------------------------------| ------- |
| minlen     |   Minimum length of the password                     | 6 |
| maxlen     |   Maximum length of the password                     | 16 |
| minuchars  |   Minimum upper case characters required in password | 1 |
| minlchars  |   Minimum lower case characters required in password | 1 |
| minnumbers |   Minimum numbers required in password               | 1 |
| minschars  |   Minimum special characters in the password         | 1 |
| excludeuchars | Uppercase letters to exclude                      | `""` |
| excludelchars | Lowercase letters to exclude                      | `""` |
| excludenumbers | Digits to exclude                                 | `""` |
| excludeschars | Special characters to exclude                     | `""` |

Lengths and minimum counts must be non-negative integers, not booleans, and exclusions must be strings. Incorrect types raise `TypeError`. Negative values, `minlen` above `maxlen`, and minimum character counts that add up to more than `maxlen` raise `ValueError`.

If exclusions remove every character from a category with a positive minimum, `generate()` raises a `ValueError` naming that category. To omit an entire category, set its minimum to `0` and exclude all its characters.


## Changes in version 3

- Configure password lengths, minimum character counts, and exclusions when creating a `PasswordGenerator` ([#171](https://github.com/suryasr007/random-password-generator/issues/171)). Existing code that sets attributes after construction still works.

## Update V2.2.0
Application is now minimal(No dependencies). The API and WEB version are moved to https://github.com/suryasr007/rpg-web

## Update V2.1.0
Version 2.1.0 began using [`secrets.choice`](https://docs.python.org/3/library/secrets.html#secrets.choice) for character selection on Python 3.6 and newer.

## Update V1.1.0
From version 1.1.0, Characters can be excluded from the required password by setting the properties on PasswordGenerator object

example:
``` python
  pwo = PasswordGenerator()

  pwo.excludeuchars = "ABCDEFTUVWXY" # (Optional)
  pwo.excludelchars = "abcdefghijkl" # (Optional)
  pwo.excludenumbers = "012345" # (Optional)
  pwo.excludeschars = "!$%^" # (Optional)
```


## Generate a custom password
```python
from password_generator import PasswordGenerator

pwo = PasswordGenerator(minlen=30, maxlen=30, minuchars=2, minlchars=3, excludeuchars="IO")
password = pwo.generate()
```

## Generate a password from given characters

`shuffle_password(password, maxlen)` samples from the supplied string with replacement, so characters can repeat and the result can be longer than the input. `maxlen` is the exact output length and must be a non-negative integer (not a boolean). A length of `0` returns `""`; a positive length requires a non-empty string.

```python
pwo = PasswordGenerator()
password = pwo.shuffle_password("abc123!@#", 20)
```

## Generate a password without repeated characters

`non_duplicate_password(maxlen)` uses the built-in pool of 80 distinct characters. A length of 80 is valid; a longer request raises `ValueError`.

``` python
  pwo = PasswordGenerator()

  # length of required password
  pwo.non_duplicate_password(20)
```

## Contributions
Contributions are welcomed via PR.

## License
 * [MIT](LICENSE)
