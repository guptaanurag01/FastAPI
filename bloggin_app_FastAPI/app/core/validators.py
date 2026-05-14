import re
from app.core.exceptions import ValidationError

class PasswordValidator:
    @staticmethod
    def validate_password(password: str) -> None:
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters long")
        
        if not re.search(r"[A-Za-z]", password):
            raise ValidationError("Password must contain at least one letter")
        
        if not re.search(r"\d", password):
            raise ValidationError("Password must contain at least one digit")
        
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            raise ValidationError("Password must contain at least one special character")
    
class EmailValidator:
    @staticmethod
    def validate_email(email: str) -> None:
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if not re.match(pattern, email):
            raise ValidationError("Invalid email format")
    
class StringValidator:
    @staticmethod
    def validate_string(value: str, min_length: int = 1, max_length: int = 255) -> None:
        if not value or not value.strip():
            raise ValidationError("Value cannot be empty")

        if len(value) < min_length:
            raise ValidationError(f"Value must be at least {min_length} characters long")

        if len(value) > max_length:
            raise ValidationError(f"Value must be no more than {max_length} characters long")