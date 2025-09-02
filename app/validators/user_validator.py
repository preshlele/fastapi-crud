import re
from datetime import datetime
from typing import Optional


class UserValidator:
    """Contains all validation logic for User entities"""

    @staticmethod
    def validate_name(value: Optional[str], field_name: str) -> str:
        """Validate name fields (firstname, lastname, emergency_name)"""
        if value is None:
            return value

        # Remove extra whitespace
        value = value.strip()

        # Check if empty after stripping
        if not value:
            raise ValueError(f'{field_name} cannot be empty')

        # Check minimum length
        if len(value) < 2:
            raise ValueError(
                f'{field_name} must be at least 2 characters long')

        # Check maximum length
        if len(value) > 50:
            raise ValueError(f'{field_name} must be less than 50 characters')

        # Check for valid characters (letters, spaces, hyphens, apostrophes)
        if not re.match(r"^[a-zA-Z\s\-']+$", value):
            raise ValueError(
                f'{field_name} must contain only letters, spaces, hyphens, and apostrophes')

        return value.title()  # Return title case

    @staticmethod
    def validate_date_of_birth(value: str) -> str:
        """Validate date of birth"""
        if not isinstance(value, str):
            raise ValueError('Date of birth must be a string')

        if not re.match(r'\d{2}/\d{2}/\d{4}', value):
            raise ValueError('Date must be in DD/MM/YYYY format')

        try:
            # Validate that it's a proper date by parsing it
            date_obj = datetime.strptime(value, '%d/%m/%Y')

            # Check that date is in the past
            if date_obj > datetime.now():
                raise ValueError('Date of birth must be in the past')

            # Check minimum age (e.g., 13 years old)
            min_age_date = datetime.now().replace(year=datetime.now().year - 13)
            if date_obj > min_age_date:
                raise ValueError('User must be at least 13 years old')

            # Check maximum age (e.g., 18 years old)
            max_age_date = datetime.now().replace(year=datetime.now().year - 18)
            if date_obj < max_age_date:
                raise ValueError(
                    'Invalid birth date - age cannot exceed 18 years')

            return value
        except ValueError as e:
            if any(msg in str(e) for msg in ["Date of birth must be in the past", "User must be at least", "Invalid birth date"]):
                raise e
            raise ValueError(
                'Invalid date. Please use a valid date in DD/MM/YYYY format.')

    @staticmethod
    def validate_phone_number(value: str, field_name: str) -> str:
        """Validate phone number fields"""
        if not isinstance(value, str):
            raise ValueError(f'{field_name} must be a string')

        # Remove all non-digit characters except +
        cleaned = re.sub(r'[^\d+]', '', value)

        # Check if it starts with + and has valid format
        if cleaned.startswith('+'):
            if re.match(r'^\+\d{10,14}$', cleaned):
                return cleaned
            else:
                raise ValueError(
                    f'{field_name} with country code must be +followed by 10-14 digits')
        else:
            # Local phone number validation
            if re.match(r'^\d{10,11}$', cleaned):
                return cleaned
            else:
                raise ValueError(
                    f'{field_name} must be 10-11 digits for local numbers')

    @staticmethod
    def validate_email(value: str) -> str:
        """Validate email with additional business rules"""
        if not isinstance(value, str):
            raise ValueError('Email must be a string')

        email_str = value.lower()

        # Check for common disposable email domains
        disposable_domains = ['tempmail.org',
                              '10minutemail.com', 'mailinator.com']
        domain = email_str.split('@')[1] if '@' in email_str else ''

        if domain in disposable_domains:
            raise ValueError('Disposable email addresses are not allowed')

        return email_str
