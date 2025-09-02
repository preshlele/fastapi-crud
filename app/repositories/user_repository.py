from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session

from app.models.item import User
from app.schemas.item import UserCreate, UserUpdate


class BaseRepository(ABC):
    """Base repository interface"""

    def __init__(self, db: Session):
        self.db = db


class UserRepositoryInterface(ABC):
    """Interface for User repository operations"""

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        pass

    @abstractmethod
    def get_by_id(self, user_id: UUID) -> Optional[User]:
        pass

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    def create(self, user_data: dict) -> User:
        pass

    @abstractmethod
    def update(self, user_id: UUID, user_data: dict) -> Optional[User]:
        pass

    @abstractmethod
    def delete(self, user_id: UUID) -> bool:
        pass

    @abstractmethod
    def count(self) -> int:
        pass


class UserRepository(BaseRepository, UserRepositoryInterface):
    """Concrete implementation of User repository"""

    def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination"""
        return self.db.query(User).offset(skip).limit(limit).all()

    def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Get user by ID"""
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        return self.db.query(User).filter(User.email == email).first()

    def create(self, user_data: dict) -> User:
        """Create a new user"""
        db_user = User(**user_data)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def update(self, user_id: UUID, user_data: dict) -> Optional[User]:
        """Update an existing user"""
        db_user = self.get_by_id(user_id)
        if not db_user:
            return None

        for key, value in user_data.items():
            if hasattr(db_user, key) and value is not None:
                setattr(db_user, key, value)

        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def delete(self, user_id: UUID) -> bool:
        """Delete a user"""
        db_user = self.get_by_id(user_id)
        if not db_user:
            return False

        self.db.delete(db_user)
        self.db.commit()
        return True

    def count(self) -> int:
        """Get total count of users"""
        return self.db.query(User).count()

    def get_active_users(self) -> List[User]:
        """Get all active users"""
        return self.db.query(User).filter(User.is_active == True).all()

    def get_users_by_name(self, name: str) -> List[User]:
        """Search users by first or last name"""
        return self.db.query(User).filter(
            (User.firstname.ilike(f"%{name}%")) |
            (User.lastname.ilike(f"%{name}%"))
        ).all()
