
from sqlalchemy import Column, Integer, JSON, Time, Numeric, DateTime
from datetime import time
from sqlalchemy.sql import func

from config.database import Base


class BusinessSettings(Base):
    __tablename__ = "business_settings"

    id = Column(
        Integer,
        primary_key=True,
        default=1
    )

    # Días habilitados:
    # monday, tuesday, wednesday, thursday,
    # friday, saturday, sunday
    working_days = Column(
        JSON,
        nullable=False,
        default=lambda: [
            "thursday",
            "friday",
            "saturday",
            "sunday"
        ]
    )

    opening_time = Column(
        Time,
        nullable=False,
        default=time(21, 0)
    )

    closing_time = Column(
        Time,
        nullable=False,
        default=time(3, 0)
    )

    # Costo actual del delivery
    delivery_fee = Column(
        Numeric(10, 2),
        nullable=False,
        default=1000.00
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
