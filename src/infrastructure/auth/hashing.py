from typing import final, override

import bcrypt

from src.application.users.interfaces.password import PasswordHasherProtocol


@final
class BcryptPasswordHasher(PasswordHasherProtocol):
    """Implement password cryptography operations using bcrypt.

    Provide secure, one-way hashing and verification of passwords,
    adhering to modern security standards for credential storage.
    """

    @override
    def hash(self, password: str) -> str:
        """Generate a secure bcrypt hash from a plain text password.

        Args:
            password: The plain text string provided by the user.

        Returns:
            str: The cryptographically hashed representation of the password.

        """
        pwd_bytes = password.encode("utf-8")
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password=pwd_bytes, salt=salt)
        return hashed_password.decode("utf-8")

    @override
    def verify(self, plain_password: str, hashed_password: str) -> bool:
        """Validate a plain text password against an existing bcrypt hash.

        Args:
            plain_password: The plain text string attempting authentication.
            hashed_password: The stored bcrypt hash to verify against.

        Returns:
            bool: True if the plain password matches the hash, False otherwise.

        """
        password_byte_enc = plain_password.encode("utf-8")
        hashed_password_bytes = hashed_password.encode("utf-8")
        return bcrypt.checkpw(password=password_byte_enc, hashed_password=hashed_password_bytes)
