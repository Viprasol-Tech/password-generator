"""
Practical examples of using password-generator.
"""

from password_generator import (
    PasswordGenerator,
    generate,
    generate_batch,
)


def example_1_basic():
    """Example 1: Generate a single secure password."""
    print("=" * 60)
    print("Example 1: Generate a single password")
    print("=" * 60)

    pwd = generate()
    print(f"Generated password: {pwd}")
    print(f"Length: {len(pwd)}\n")


def example_2_custom_length():
    """Example 2: Generate passwords with specific length."""
    print("=" * 60)
    print("Example 2: Passwords with different lengths")
    print("=" * 60)

    for length in [8, 12, 16, 20]:
        pwd = generate(length=length)
        print(f"{length}-char password: {pwd}")

    print()


def example_3_without_special():
    """Example 3: Generate alphanumeric-only passwords."""
    print("=" * 60)
    print("Example 3: Alphanumeric-only passwords")
    print("=" * 60)

    pwd = generate(length=16, special=False)
    print(f"Alphanumeric password: {pwd}")
    print(f"Contains only letters and numbers: {all(c.isalnum() for c in pwd)}\n")


def example_4_batch_generation():
    """Example 4: Generate multiple passwords at once."""
    print("=" * 60)
    print("Example 4: Generate batch of passwords")
    print("=" * 60)

    passwords = generate_batch(count=5, length=16)
    print("Generated 5 passwords:")
    for i, pwd in enumerate(passwords, 1):
        print(f"  {i}. {pwd}")

    print()


def example_5_exclude_ambiguous():
    """Example 5: Generate passwords without ambiguous characters."""
    print("=" * 60)
    print("Example 5: Exclude ambiguous characters (i, l, 1, O, 0)")
    print("=" * 60)

    gen = PasswordGenerator(length=16, exclude_ambiguous=True)
    pwd = gen.generate()
    print(f"Generated password: {pwd}")
    print(f"No ambiguous characters: {not any(c in 'il1Lo0O' for c in pwd)}\n")


def example_6_custom_options():
    """Example 6: Fine-grained control over password composition."""
    print("=" * 60)
    print("Example 6: Custom password options")
    print("=" * 60)

    # Only uppercase and lowercase (no digits or special)
    pwd1 = generate(uppercase=True, lowercase=True, digits=False, special=False)
    print(f"Letters only: {pwd1}")

    # Only digits and special characters
    pwd2 = generate(uppercase=False, lowercase=False, digits=True, special=True)
    print(f"Digits + special: {pwd2}")

    # Only uppercase and digits
    pwd3 = generate(uppercase=True, lowercase=False, digits=True, special=False)
    print(f"Uppercase + digits: {pwd3}\n")


def example_7_class_usage():
    """Example 7: Using PasswordGenerator class for reuse."""
    print("=" * 60)
    print("Example 7: Reusing PasswordGenerator instance")
    print("=" * 60)

    # Create a generator for strong 20-character passwords
    strong_gen = PasswordGenerator(length=20)

    # Generate 3 passwords using the same configuration
    for i in range(3):
        pwd = strong_gen.generate()
        print(f"Strong password {i + 1}: {pwd}")

    print()


def example_8_use_cases():
    """Example 8: Real-world use cases."""
    print("=" * 60)
    print("Example 8: Real-world use cases")
    print("=" * 60)

    # User account password
    user_pwd = generate(length=16)
    print(f"User account password: {user_pwd}")

    # API key (simpler, no special chars)
    api_key = generate(length=32, special=False)
    print(f"API key: {api_key}")

    # PIN (digits only)
    pin = generate(length=6, uppercase=False, lowercase=False, digits=True, special=False)
    print(f"PIN: {pin}")

    # Backup codes (no ambiguous chars)
    gen = PasswordGenerator(length=12, exclude_ambiguous=True)
    codes = gen.generate_batch(count=3)
    print("Backup codes:")
    for i, code in enumerate(codes, 1):
        print(f"  {i}. {code}\n")


def main():
    """Run all examples."""
    example_1_basic()
    example_2_custom_length()
    example_3_without_special()
    example_4_batch_generation()
    example_5_exclude_ambiguous()
    example_6_custom_options()
    example_7_class_usage()
    example_8_use_cases()

    print("=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
