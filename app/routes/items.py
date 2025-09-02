from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import item as schemas
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}},
)


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    """Dependency to get UserService with injected repository"""
    user_repository = UserRepository(db)
    return UserService(user_repository)


@router.get("/", response_model=List[schemas.User])
def get_users(
    skip: int = 0,
    limit: int = 100,
    user_service: UserService = Depends(get_user_service)
):
    """Get all users with pagination"""
    return user_service.get_all_users(skip=skip, limit=limit)


@router.post("/", response_model=schemas.UserCreate, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: schemas.UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    """Create a new user"""
    new_user = user_service.create_user(user_data)
    return {
        "userId": new_user.id,
        "message": "User created successfully",
    }


@router.get("/{user_id}", response_model=schemas.User)
def get_user(
    user_id: UUID,
    user_service: UserService = Depends(get_user_service)
):
    """Get a specific user by ID"""
    return user_service.get_user_by_id(user_id)


@router.put("/{user_id}", response_model=schemas.User)
def update_user(
    user_id: UUID,
    user_data: schemas.UserUpdate,
    user_service: UserService = Depends(get_user_service)
):
    """Update an existing user"""
    return user_service.update_user(user_id, user_data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: UUID,
    user_service: UserService = Depends(get_user_service)
):
    """Delete a user"""
    user_service.delete_user(user_id)
    return {
        "message": f"User with ID {user_id} deleted successfully",
        "status": "success"
    }


# Additional endpoints for enhanced functionality
@router.get("/search/name/{name}", response_model=List[schemas.User])
def search_users_by_name(
    name: str,
    user_service: UserService = Depends(get_user_service)
):
    """Search users by name"""
    return user_service.search_users_by_name(name)


@router.get("/filter/active", response_model=List[schemas.User])
def get_active_users(
    user_service: UserService = Depends(get_user_service)
):
    """Get all active users"""
    active = user_service.get_active_users()
    return {"active_users": active}


@router.get("/stats/count")
def get_user_count(
    user_service: UserService = Depends(get_user_service)
):
    """Get total count of users"""
    count = user_service.get_user_count()
    return {"total_users": count}
