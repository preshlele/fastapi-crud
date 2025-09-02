from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.sql import func
import uuid
from sqlalchemy.types import TypeDecorator
from sqlalchemy.dialects.postgresql import UUID as pgUUID

from app.database import Base


class UUID(TypeDecorator):
    impl = String
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        elif isinstance(value, str):
            return value
        else:
            return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        else:
            return uuid.UUID(value)


class User(Base):
    __tablename__ = "users"

    id = Column(UUID, primary_key=True,
                default=lambda: str(uuid.uuid4()), index=True)
    firstname = Column(String, nullable=False)
    lastname = Column(String, nullable=True)
    email = Column(String, unique=True, index=True, nullable=False)
    phone_number = Column(String, nullable=False)
    dob = Column(String, nullable=False)
    emergency_contact = Column(String, nullable=False)
    emergency_name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
