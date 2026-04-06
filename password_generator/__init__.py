"""
password-generator - Generate secure passwords

Part of Viprasol Utilities: https://viprasol.com
"""

__version__ = "0.1.0"
__author__ = "Viprasol"
__email__ = "hello@viprasol.com"
__url__ = "https://viprasol.com"

from .core import (
    PasswordGenerator,
    generate,
    generate_batch,
    main,
    process,
)

__all__ = [
    "PasswordGenerator",
    "generate",
    "generate_batch",
    "main",
    "process",
]
