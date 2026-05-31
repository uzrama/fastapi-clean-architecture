from typing import Protocol


class PasswordHasherProtocol(Protocol):
    """Define the contract for password cryptography operations.

    Abstract the specific hashing algorithm (e.g., bcrypt, argon2) away
    from the application's core business logic to ensure security
    implementations can be swapped easily.
    """

    def hash(self, password: str) -> str:
        """Generate a secure hash from a plain text password.

        Args:
            password: The plain text string provided by the user.

        Returns:
            str: The cryptographically hashed representation of the password.

        """
        ...

    def verify(self, plain_password: str, hashed_password: str) -> bool:
        """Validate a plain text password against an existing hash.

        Args:
            plain_password: The plain text string attempting authentication.
            hashed_password: The stored cryptographic hash to verify against.

        Returns:
            bool: True if the plain password matches the hash, False otherwise.

        """
        ...
