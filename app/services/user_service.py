from typing import List
from uuid import UUID
from fastapi import HTTPException, status

from app.repositories.user_repository import UserRepositoryInterface
from app.validators.user_validator import UserValidator
from app.schemas.item import UserCreate, UserUpdate, User
from app.models.item import User as UserModel


class UserService:
    """Service layer for User business logic"""

    def __init__(self, user_repository: UserRepositoryInterface):
        self.user_repository = user_repository
        self.validator = UserValidator()

    def get_all_users(self, skip: int = 0, limit: int = 100) -> List[UserModel]:
        """Get all users with pagination"""
        if limit > 100:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Limit cannot exceed 100"
            )
        return self.user_repository.get_all(skip=skip, limit=limit)

    def get_user_by_id(self, user_id: UUID) -> UserModel:
        """Get user by ID"""
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user

    def create_user(self, user_data: UserCreate) -> UserModel:
        """Create a new user with business logic validation"""
        # Convert to dict and apply custom validations
        user_dict = user_data.model_dump()

        # FIRST: Apply custom validations BEFORE any database operations
        try:
            user_dict = self._apply_validations(user_dict)
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )

        # SECOND: Additional business logic validations
        self._validate_user_data(user_dict)

        # THIRD: Check if email already exists (after validation)
        existing_user = self.user_repository.get_by_email(user_dict["email"])
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # FINALLY: Create the user in database
        return self.user_repository.create(user_dict)

    def update_user(self, user_id: UUID, user_data: UserUpdate) -> UserModel:
        """Update an existing user"""
        # Check if user exists
        existing_user = self.user_repository.get_by_id(user_id)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # Convert to dict excluding unset values
        update_dict = user_data.model_dump(exclude_unset=True)

        # If email is being updated, check for conflicts
        if "email" in update_dict:
            email_user = self.user_repository.get_by_email(
                update_dict["email"])
            if email_user and email_user.id != user_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )

        # Apply custom validations to update data
        if update_dict:
            update_dict = self._apply_validations(update_dict)

        updated_user = self.user_repository.update(user_id, update_dict)
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return updated_user

    def delete_user(self, user_id: UUID) -> bool:
        """Delete a user"""
        success = self.user_repository.delete(user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return success

    def get_user_count(self) -> int:
        """Get total count of users"""
        return self.user_repository.count()

    def search_users_by_name(self, name: str) -> List[UserModel]:
        """Search users by name"""
        if len(name) < 2:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Search term must be at least 2 characters"
            )
        return self.user_repository.get_users_by_name(name)

    def get_active_users(self) -> List[UserModel]:
        """Get all active users"""
        return self.user_repository.get_active_users()

    def _validate_user_data(self, user_data: dict) -> None:
        """Apply business logic validations"""
        # Add any additional business rules here
        pass

    def _apply_validations(self, user_data: dict) -> dict:
        """Apply custom validations using the validator"""
        validated_data = user_data.copy()

        # Validate names
        if "firstname" in validated_data:
            validated_data["firstname"] = self.validator.validate_name(
                validated_data["firstname"], "firstname"
            )

        if "lastname" in validated_data:
            validated_data["lastname"] = self.validator.validate_name(
                validated_data["lastname"], "lastname"
            )

        if "emergency_name" in validated_data:
            validated_data["emergency_name"] = self.validator.validate_name(
                validated_data["emergency_name"], "emergency_name"
            )

        # Validate date of birth
        if "dob" in validated_data:
            validated_data["dob"] = self.validator.validate_date_of_birth(
                validated_data["dob"]
            )

        # Validate phone numbers
        if "phone_number" in validated_data:
            validated_data["phone_number"] = self.validator.validate_phone_number(
                validated_data["phone_number"], "phone_number"
            )

        if "emergency_contact" in validated_data:
            validated_data["emergency_contact"] = self.validator.validate_phone_number(
                validated_data["emergency_contact"], "emergency_contact"
            )

        # Validate email
        if "email" in validated_data:
            validated_data["email"] = self.validator.validate_email(
                validated_data["email"]
            )

        return validated_data
