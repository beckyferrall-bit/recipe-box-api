from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(password: str) -> str:
    """Return a secure hash for the given plaintext password."""
    return generate_password_hash(password, method="pbkdf2:sha256")


def verify_password(stored_hash: str, candidate_password: str) -> bool:
    """Return True if the candidate_password matches the stored hash."""
    return check_password_hash(stored_hash, candidate_password)

