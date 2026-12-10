from sqlalchemy import Column, String, BigInteger
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database.core import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    currentBalance = Column(BigInteger, nullable=False)
    password_hash = Column(String, nullable=False)

    def __ref__(self):
        return f"<User(name='{self.name}', currentBalance='{self.currentBalance})>"
    