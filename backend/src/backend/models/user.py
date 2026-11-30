from datetime import datetime
from uuid import UUID

from sqlalchemy import String, DateTime, func, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column

from backend.core.database import Base




class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=text("gen_random_uuid()"))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())




