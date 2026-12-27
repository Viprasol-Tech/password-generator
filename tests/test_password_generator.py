"""
Comprehensive tests for password-generator.
"""

import re
from pathlib import Path

import pytest

from password_generator import (
    PasswordGenerator,
    generate,
    generate_batch,
    process,
)


class TestPasswordGenerator:
    """Test PasswordGenerator class."""

    def test_init_valid_length(self):
        """Test initialization with valid length."""
        gen = PasswordGenerator(length=16)
        assert gen.length == 16

    def test_init_min_length(self):
        """Test initialization with minimum valid length."""
        gen = PasswordGenerator(length=8)
        assert gen.length == 8

    def test_init_max_length(self):
        """Test initialization with maximum valid length."""
        gen = PasswordGenerator(length=128)
        assert gen.length == 128

    def test_init_invalid_length_too_short(self):
        """Test initialization with length too short."""
        with pytest.raises(ValueError, match="between 8 and 128"):
            PasswordGenerator(length=7)

    def test_init_invalid_length_too_long(self):
        """Test initialization with length too long."""
        with pytest.raises(ValueError, match="between 8 and 128"):
            PasswordGenerator(length=129)

    def test_init_no_character_types(self):
        """Test initialization with no character types selected."""
        with pytest.raises(ValueError, match="At least one"):
            PasswordGenerator(
                use_uppercase=False,
                use_lowercase=False,
                use_digits=False,
                use_special=False,
            )

    def test_generate_default(self):
        """Test generating password with defaults."""
        gen = PasswordGenerator()
        pwd = gen.generate()
        assert isinstance(pwd, str)
        assert len(pwd) == 16

    def test_generate_custom_length(self):
        """Test generating password with custom length."""
        for length in [8, 12, 20, 64]:
            gen = PasswordGenerator(length=length)
            pwd = gen.generate()
            assert len(pwd) == length

    def test_generate_contains_uppercase(self):
        """Test that password contains uppercase when enabled."""
        gen = PasswordGenerator(use_lowercase=False, use_digits=False, use_special=False)
        pwd = gen.generate()
        assert any(c.isupper() for c in pwd)

    def test_generate_contains_lowercase(self):
        """Test that password contains lowercase when enabled."""
        gen = PasswordGenerator(use_uppercase=False, use_digits=False, use_special=False)
        pwd = gen.generate()
        assert any(c.islower() for c in pwd)

    def test_generate_contains_digits(self):
        """Test that password contains digits when enabled."""
        gen = PasswordGenerator(use_uppercase=False, use_lowercase=False, use_special=False)
        pwd = gen.generate()
        assert any(c.isdigit() for c in pwd)

    def test_generate_contains_special(self):
        """Test that password contains special chars when enabled."""
        gen = PasswordGenerator(use_uppercase=False, use_lowercase=False, use_digits=False)
        pwd = gen.generate()
        assert any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in pwd)

    def test_generate_excludes_uppercase(self):
        """Test that password excludes uppercase when disabled."""
        gen = PasswordGenerator(use_uppercase=False)
        pwd = gen.generate()
        assert not any(c.isupper() for c in pwd)

    def test_generate_excludes_lowercase(self):
        """Test that password excludes lowercase when disabled."""
        gen = PasswordGenerator(use_lowercase=False)
        pwd = gen.generate()
        assert not any(c.islower() for c in pwd)

    def test_generate_excludes_digits(self):
        """Test that password excludes digits when disabled."""
        gen = PasswordGenerator(use_digits=False)
        pwd = gen.generate()
        assert not any(c.isdigit() for c in pwd)

    def test_generate_excludes_special(self):
        """Test that password excludes special chars when disabled."""
        gen = PasswordGenerator(use_special=False)
        pwd = gen.generate()
        assert all(c.isalnum() for c in pwd)

    def test_generate_exclude_ambiguous(self):
        """Test excluding ambiguous characters."""
        gen = PasswordGenerator(exclude_ambiguous=True)
        pwd = gen.generate()
        ambiguous = "il1Lo0O"
        assert not any(c in ambiguous for c in pwd)

    def test_generate_uniqueness(self):
        """Test that multiple passwords are different."""
        gen = PasswordGenerator()
        passwords = [gen.generate() for _ in range(10)]
        # All should be unique (very high probability)
        assert len(set(passwords)) == len(passwords)

    def test_generate_batch_single(self):
        """Test generating single password via batch."""
        gen = PasswordGenerator()
        passwords = gen.generate_batch(count=1)
        assert len(passwords) == 1
        assert isinstance(passwords[0], str)

    def test_generate_batch_multiple(self):
        """Test generating multiple passwords."""
        gen = PasswordGenerator()
        passwords = gen.generate_batch(count=10)
        assert len(passwords) == 10
        assert all(isinstance(p, str) for p in passwords)
        assert len(set(passwords)) == 10  # All unique

    def test_generate_batch_max(self):
        """Test generating maximum batch count."""
        gen = PasswordGenerator()
        passwords = gen.generate_batch(count=100)
        assert len(passwords) == 100

    def test_generate_batch_invalid_count_zero(self):
        """Test batch with count=0."""
        gen = PasswordGenerator()
        with pytest.raises(ValueError, match="between 1 and 100"):
            gen.generate_batch(count=0)

    def test_generate_batch_invalid_count_too_high(self):
        """Test batch with count > 100."""
        gen = PasswordGenerator()
        with pytest.raises(ValueError, match="between 1 and 100"):
            gen.generate_batch(count=101)


class TestGenerateFunction:
    """Test generate() convenience function."""

    def test_generate_default(self):
        """Test generate with defaults."""
        pwd = generate()
        assert isinstance(pwd, str)
        assert len(pwd) == 16

    def test_generate_custom_length(self):
        """Test generate with custom length."""
        pwd = generate(length=20)
        assert len(pwd) == 20

    def test_generate_no_special(self):
        """Test generate without special characters."""
        pwd = generate(special=False)
        assert all(c.isalnum() for c in pwd)

    def test_generate_only_alphanumeric(self):
        """Test generate with only alphanumeric."""
        pwd = generate(length=16, special=False)
        assert all(c.isalnum() for c in pwd)


class TestGenerateBatchFunction:
    """Test generate_batch() convenience function."""

    def test_generate_batch_default(self):
        """Test generate_batch with defaults."""
        passwords = generate_batch()
        assert len(passwords) == 5
        assert all(len(p) == 16 for p in passwords)

    def test_generate_batch_custom(self):
        """Test generate_batch with custom count and length."""
        passwords = generate_batch(count=8, length=20)
        assert len(passwords) == 8
        assert all(len(p) == 20 for p in passwords)

    def test_generate_batch_exclude_ambiguous(self):
        """Test generate_batch honors exclude_ambiguous (digits only: no 0/1)."""
        passwords = generate_batch(
            count=5,
            length=40,
            uppercase=False,
            lowercase=False,
            special=False,
            exclude_ambiguous=True,
        )
        assert all(c not in "0O1lLiI" for p in passwords for c in p)


class TestCLI:
    """Test the command-line entry point."""

    def test_cli_exclude_ambiguous_flag(self, capsys, monkeypatch):
        """CLI --exclude-ambiguous must drop ambiguous chars (digits only: no 0/1)."""
        from password_generator.core import main

        monkeypatch.setattr(
            "sys.argv",
            [
                "password-generator",
                "--exclude-ambiguous",
                "--no-uppercase",
                "--no-lowercase",
                "--no-special",
                "-l",
                "60",
                "-c",
                "2",
            ],
        )
        main()
        out = capsys.readouterr().out
        assert out.strip()
        assert "0" not in out and "1" not in out


class TestProcessFunction:
    """Test process() compatibility function."""

    def test_process_default(self):
        """Test process with defaults."""
        result = process()
        assert isinstance(result, str)
        assert len(result) == 16

    def test_process_custom_length(self):
        """Test process with custom length."""
        result = process(length=20)
        assert len(result) == 20

    def test_process_single_password(self):
        """Test process generating single password."""
        result = process(count=1)
        assert isinstance(result, str)
        assert "\n" not in result

    def test_process_multiple_passwords(self):
        """Test process generating multiple passwords."""
        result = process(count=3)
        passwords = result.split("\n")
        assert len(passwords) == 3


class TestSecurityProperties:
    """Test security properties of generated passwords."""

    def test_randomness(self):
        """Test that passwords are sufficiently random."""
        gen = PasswordGenerator()
        first = gen.generate()
        second = gen.generate()
        assert first != second

    def test_character_distribution(self):
        """Test that character types are well distributed."""
        gen = PasswordGenerator(length=100)
        pwd = gen.generate()

        has_upper = any(c.isupper() for c in pwd)
        has_lower = any(c.islower() for c in pwd)
        has_digit = any(c.isdigit() for c in pwd)
        has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in pwd)

        assert has_upper and has_lower and has_digit and has_special


class TestPackaging:
    """Test packaging metadata."""

    def test_documented_command_is_installed(self):
        """Test that the README's `password-generator` command is declared."""
        tomllib = pytest.importorskip("tomllib")  # stdlib from Python 3.11
        pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
        scripts = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"]["scripts"]
        assert scripts["password-generator"] == "password_generator.core:main"
