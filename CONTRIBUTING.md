# Contributing to password-generator

We love your input! We want to make contributing to this project as easy and transparent as possible.

## Development Setup

```bash
git clone https://github.com/viprasol/password-generator
cd password-generator
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
pytest --cov=password_generator  # With coverage
```

## Code Style

We use:
- **black** for code formatting
- **flake8** for linting
- **mypy** for type checking
- **ruff** for fast linting

```bash
black password_generator/ tests/
flake8 password_generator/ tests/
mypy password_generator/
ruff check password_generator/ tests/
```

## Pull Request Process

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Reporting Bugs

Please use the [GitHub Issues](https://github.com/viprasol/password-generator/issues) page.

## Questions?

Feel free to open an issue with the question label or email hello@viprasol.com.

---

Made with heart by [Viprasol](https://viprasol.com)
