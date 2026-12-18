from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_ACTIVITY_SOURCES = ("cert", "simulator")


class ActivityLog(Base):
    """Employee activity event log used for behavioral profiling and anomaly detection."""

    __tablename__ = "activity_logs"
    __table_args__ = (
        CheckConstraint(
            "source IN ('cert', 'simulator')",
            name="ck_activity_logs_source",
        ),
        # Composite index for loading a single employee's activity within a time window.
        Index("ix_activity_logs_employee_id_timestamp", "employee_id", "timestamp"),
        # Index for time-window queries across all employees.
        Index("ix_activity_logs_timestamp", "timestamp"),
        # Index for filtering and aggregating events by event_type.
        Index("ix_activity_logs_event_type", "event_type"),
    )

    id = Column(BigInteger, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    event_type = Column(String(50), nullable=False)
    # Always store in UTC; records when the event occurred, not when it was inserted.
    timestamp = Column(DateTime(timezone=True), nullable=False)
    details = Column(
        JSONB,
        nullable=False,
        default=dict,
        server_default=text("'{}'::jsonb"),
    )
    source = Column(String(30), nullable=False)
    # Ground-truth evaluation label only (NULL = normal activity); NEVER use this column as a model feature.
    scenario_label = Column(String(50), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    employee = relationship("Employee", back_populates="activity_logs")
