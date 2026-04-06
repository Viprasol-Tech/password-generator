# password-generator

> Generate secure, customizable passwords with various character sets

A lightweight utility by [Viprasol](https://viprasol.com) for developers who need quick, reliable password generation.

## Features

- ✨ **Cryptographically Secure** - Uses `secrets` module for true randomness
- 🎯 **Highly Configurable** - Control length, character types, and special options
- 📦 **Zero Dependencies** - Uses only Python standard library
- 🔧 **Easy to Use** - Simple API with sensible defaults
- 📚 **Well-Documented** - Comprehensive examples and CLI interface
- 🧪 **Thoroughly Tested** - 35+ test cases covering all functionality

## Installation

```bash
pip install password-generator
```

Or using pipx for CLI usage:

```bash
pipx install password-generator
```

## Quick Start

### Python API

```python
from password_generator import generate, generate_batch

# Generate a single password (16 chars by default)
password = generate()
print(password)  # e.g., "aB3$cD4%eF5^gH6&"

# Custom length
password = generate(length=20)

# Without special characters
password = generate(special=False)

# Generate multiple passwords
passwords = generate_batch(count=5, length=16)
for pwd in passwords:
    print(pwd)
```

### Command Line

```bash
# Generate one 16-character password
password-generator

# Custom length
password-generator -l 20

# Generate 5 passwords
password-generator -c 5

# No special characters
password-generator --no-special

# Exclude ambiguous characters (i, l, 1, O, 0, etc.)
password-generator --exclude-ambiguous

# Combine options
password-generator -l 20 -c 10 --no-special
```

## Usage Examples

### Example 1: Basic Password Generation

```python
from password_generator import generate

# Default: 16 characters with all character types
pwd = generate()
print(pwd)  # "aB3$cD4%eF5^gH6&"
```

### Example 2: Specific Length

```python
from password_generator import generate

# Generate passwords of different lengths
for length in [8, 12, 16, 20]:
    pwd = generate(length=length)
    print(f"{length}-char: {pwd}")
```

### Example 3: Alphanumeric Only

```python
from password_generator import generate

# No special characters
pwd = generate(length=16, special=False)
print(pwd)  # "aBcDefGhIjKlMnOp"
```

### Example 4: Batch Generation

```python
from password_generator import generate_batch

# Generate 10 passwords at once
passwords = generate_batch(count=10, length=16)

for i, pwd in enumerate(passwords, 1):
    print(f"{i}. {pwd}")
```

### Example 5: Custom Character Sets

```python
from password_generator import generate

# Only uppercase and lowercase
pwd = generate(digits=False, special=False)

# Only digits and special characters
pwd = generate(uppercase=False, lowercase=False)

# Only uppercase and digits
pwd = generate(lowercase=False, special=False)
```

### Example 6: Exclude Ambiguous Characters

```python
from password_generator import PasswordGenerator

# Useful for handwritten passwords or verbal communication
gen = PasswordGenerator(exclude_ambiguous=True)
pwd = gen.generate()
# Won't contain: i, l, 1, L, o, 0, O
print(pwd)
```

### Example 7: Reusable Generator

```python
from password_generator import PasswordGenerator

# Create a generator with your preferred configuration
strong_gen = PasswordGenerator(length=20, special=True)

# Reuse it for multiple passwords
for i in range(3):
    pwd = strong_gen.generate()
    print(pwd)
```

### Example 8: Real-World Use Cases

```python
from password_generator import generate, PasswordGenerator

# User account password (strong, full character set)
user_pwd = generate(length=16)
print(f"User password: {user_pwd}")

# API key (longer, no special chars for URL safety)
api_key = generate(length=32, special=False)
print(f"API key: {api_key}")

# PIN (digits only)
pin = generate(
    length=6,
    uppercase=False,
    lowercase=False,
    digits=True,
    special=False
)
print(f"PIN: {pin}")

# Backup codes (readable, no ambiguous chars)
gen = PasswordGenerator(length=12, exclude_ambiguous=True)
codes = gen.generate_batch(count=5)
for i, code in enumerate(codes, 1):
    print(f"Backup code {i}: {code}")
```

## API Reference

### `generate(length=16, uppercase=True, lowercase=True, digits=True, special=True, exclude_ambiguous=False) -> str`

Generate a single secure password.

**Parameters:**
- `length` (int): Password length, 8-128 (default: 16)
- `uppercase` (bool): Include A-Z (default: True)
- `lowercase` (bool): Include a-z (default: True)
- `digits` (bool): Include 0-9 (default: True)
- `special` (bool): Include special characters (default: True)
- `exclude_ambiguous` (bool): Exclude i, l, 1, L, o, 0, O (default: False)

**Returns:** A secure random password string

**Raises:** ValueError if parameters are invalid

### `generate_batch(count=5, length=16, ...) -> list[str]`

Generate multiple passwords with the same configuration.

**Parameters:**
- `count` (int): Number of passwords, 1-100 (default: 5)
- Other parameters same as `generate()`

**Returns:** List of password strings

### `PasswordGenerator(length=16, use_uppercase=True, ...)`

Class for fine-grained password generation control.

```python
gen = PasswordGenerator(
    length=20,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_special=True,
    exclude_ambiguous=False
)

# Generate single password
pwd = gen.generate()

# Generate multiple
passwords = gen.generate_batch(count=10)
```

## Security Notes

- **Cryptographically Secure**: Uses Python's `secrets` module for true randomness
- **No External Dependencies**: Relies only on Python standard library
- **Randomness**: Each password is unique with extremely high probability
- **Length Validation**: Enforces minimum 8 characters for security

## Configuration

All options can be configured via environment variables or direct API calls. No configuration file needed.

## CLI Reference

```
usage: password-generator [-h] [-l LENGTH] [-c COUNT] [--no-uppercase]
                          [--no-lowercase] [--no-digits] [--no-special]
                          [--exclude-ambiguous]

Generate secure random passwords

options:
  -h, --help            show this help message and exit
  -l LENGTH, --length LENGTH
                        Password length (8-128, default: 16)
  -c COUNT, --count COUNT
                        Number of passwords to generate (1-100, default: 1)
  --no-uppercase        Exclude uppercase letters
  --no-lowercase        Exclude lowercase letters
  --no-digits           Exclude digits
  --no-special          Exclude special characters
  --exclude-ambiguous   Exclude ambiguous characters (i, l, 1, O, 0, etc.)
```

## Testing

The utility includes comprehensive tests:

```bash
pytest tests/ -v  # Run all tests
pytest tests/test_password_generator.py::TestPasswordGenerator -v  # Run specific tests
pytest tests/ --cov=password_generator  # With coverage
```

**Test Coverage:**
- 35+ test cases
- Unit tests for all functions and methods
- Edge case validation
- Security property verification

## Examples

Run the complete example file:

```bash
python examples/basic_example.py
```

This demonstrates:
- Basic password generation
- Custom lengths
- Alphanumeric-only passwords
- Batch generation
- Ambiguous character exclusion
- Custom configurations
- Class-based usage
- Real-world use cases

## Requirements

- Python 3.10 or higher
- No external dependencies

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details

## Support

- **Website:** [viprasol.com](https://viprasol.com)
- **Email:** [hello@viprasol.com](mailto:hello@viprasol.com)
- **Issues:** [GitHub Issues](https://github.com/viprasol/password-generator/issues)
- **Documentation:** [Full Docs](https://docs.viprasol.com/password-generator)

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

---

Made with ❤️ by [Viprasol](https://viprasol.com)
