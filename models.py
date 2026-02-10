from db import Base
from datetime import datetime, timedelta, timezone
from sqlalchemy import String, Boolean, Column, Integer, DateTime, Text

class Paste(Base):

    __tablename__ = "pastes"

    id=Column(Integer, primary_key=True, index=True)
    content=Column(Text(1000), nullable=False)
    created_at=Column(DateTime, default=datetime.now(timezone.utc))
    expires_at = Column(DateTime, nullable=True)

    is_one_time = Column(Boolean, default=False)
    is_accessed = Column(Boolean, default=False)

    password_hash = Column(String(255), nullable=True)




    