"""
Core functionality for password-generator.

Generate secure, configurable passwords with various character sets and validation.
"""

import secrets
import string
from typing import Optional


class PasswordGenerator:
    """Secure password generator with customizable options."""

    def __init__(
        self,
        length: int = 16,
        use_uppercase: bool = True,
        use_lowercase: bool = True,
        use_digits: bool = True,
        use_special: bool = True,
        exclude_ambiguous: bool = False,
    ):
        """
        Initialize password generator.

        Args:
            length: Password length (minimum 8, maximum 128)
            use_uppercase: Include uppercase letters (A-Z)
            use_lowercase: Include lowercase letters (a-z)
            use_digits: Include digits (0-9)
            use_special: Include special characters (!@#$%^&*)
            exclude_ambiguous: Exclude ambiguous characters (i, l, 1, L, o, 0, O, etc.)

        Raises:
            ValueError: If length is invalid or no character types selected
        """
        if not (8 <= length <= 128):
            raise ValueError("Password length must be between 8 and 128")

        if not any([use_uppercase, use_lowercase, use_digits, use_special]):
            raise ValueError("At least one character type must be enabled")

        self.length = length
        self.use_uppercase = use_uppercase
        self.use_lowercase = use_lowercase
        self.use_digits = use_digits
        self.use_special = use_special
        self.exclude_ambiguous = exclude_ambiguous

        self.character_set = self._build_character_set()

    def _build_character_set(self) -> str:
        """Build the character set based on configuration."""
        chars = ""

        if self.use_uppercase:
            chars += string.ascii_uppercase

        if self.use_lowercase:
            chars += string.ascii_lowercase

        if self.use_digits:
            chars += string.digits

        if self.use_special:
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"

        if self.exclude_ambiguous:
            # Remove ambiguous characters
            ambiguous = "il1Lo0O"
            chars = "".join(c for c in chars if c not in ambiguous)

        return chars

    def generate(self) -> str:
        """
        Generate a secure random password.

        Returns:
            A random password of specified length

        Examples:
            >>> gen = PasswordGenerator(length=16)
            >>> pwd = gen.generate()
            >>> len(pwd)
            16
        """
        if not self.character_set:
            raise ValueError("No characters available to generate password")

        password = "".join(
            secrets.choice(self.character_set) for _ in range(self.length)
        )
        return password

    def generate_batch(self, count: int = 1) -> list:
        """
        Generate multiple passwords.

        Args:
            count: Number of passwords to generate (1-100)

        Returns:
            List of generated passwords

        Raises:
            ValueError: If count is invalid
        """
        if not (1 <= count <= 100):
            raise ValueError("Count must be between 1 and 100")

        return [self.generate() for _ in range(count)]


def generate(
    length: int = 16,
    uppercase: bool = True,
    lowercase: bool = True,
    digits: bool = True,
    special: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """
    Generate a single secure password.

    Args:
        length: Password length (8-128, default 16)
        uppercase: Include uppercase letters
        lowercase: Include lowercase letters
        digits: Include digits
        special: Include special characters
        exclude_ambiguous: Exclude ambiguous characters

    Returns:
        A secure random password

    Examples:
        >>> pwd = generate(length=20)
        >>> len(pwd)
        20
        >>> pwd = generate(length=12, special=False)
        >>> all(c.isalnum() for c in pwd)
        True
    """
    gen = PasswordGenerator(
        length=length,
        use_uppercase=uppercase,
        use_lowercase=lowercase,
        use_digits=digits,
        use_special=special,
        exclude_ambiguous=exclude_ambiguous,
    )
    return gen.generate()


def generate_batch(
    count: int = 5,
    length: int = 16,
    uppercase: bool = True,
    lowercase: bool = True,
    digits: bool = True,
    special: bool = True,
    exclude_ambiguous: bool = False,
) -> list:
    """
    Generate multiple passwords.

    Args:
        count: Number of passwords (1-100)
        length: Password length per password
        uppercase: Include uppercase letters
        lowercase: Include lowercase letters
        digits: Include digits
        special: Include special characters
        exclude_ambiguous: Exclude ambiguous characters

    Returns:
        List of secure random passwords

    Examples:
        >>> passwords = generate_batch(count=5, length=12)
        >>> len(passwords)
        5
    """
    gen = PasswordGenerator(
        length=length,
        use_uppercase=uppercase,
        use_lowercase=lowercase,
        use_digits=digits,
        use_special=special,
        exclude_ambiguous=exclude_ambiguous,
    )
    return gen.generate_batch(count)


def process(
    data: Optional[str] = None,
    length: int = 16,
    count: int = 1,
    **kwargs,
) -> str:
    """
    Process function for compatibility.

    Args:
        data: Ignored (for API compatibility)
        length: Password length
        count: Number of passwords to generate
        **kwargs: Additional options

    Returns:
        Generated password(s)
    """
    if count == 1:
        return generate(length=length)
    else:
        return "\n".join(generate_batch(count=count, length=length))


def main():
    """Main entry point for CLI."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate secure random passwords",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  password-generator                    # Generate one 16-char password
  password-generator -l 20              # Generate one 20-char password
  password-generator -c 5               # Generate 5 passwords
  password-generator -l 12 --no-special # No special characters
  password-generator -c 10 -l 20        # 10 passwords of 20 chars each
        """,
    )

    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="Password length (8-128, default: 16)",
    )
    parser.add_argument(
        "-c",
        "--count",
        type=int,
        default=1,
        help="Number of passwords to generate (1-100, default: 1)",
    )
    parser.add_argument(
        "--no-uppercase",
        action="store_true",
        help="Exclude uppercase letters",
    )
    parser.add_argument(
        "--no-lowercase",
        action="store_true",
        help="Exclude lowercase letters",
    )
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Exclude digits",
    )
    parser.add_argument(
        "--no-special",
        action="store_true",
        help="Exclude special characters",
    )
    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="Exclude ambiguous characters (i, l, 1, O, 0, etc.)",
    )

    args = parser.parse_args()

    try:
        passwords = generate_batch(
            count=args.count,
            length=args.length,
            uppercase=not args.no_uppercase,
            lowercase=not args.no_lowercase,
            digits=not args.no_digits,
            special=not args.no_special,
            exclude_ambiguous=args.exclude_ambiguous,
        )

        for pwd in passwords:
            print(pwd)

    except ValueError as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
