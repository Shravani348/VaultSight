from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import relationship

from app.database.connection import Base


class BehaviorProfile(Base):
    """Per-employee behavioral baseline statistics for a given feature and time window."""

    __tablename__ = "behavior_profiles"
    __table_args__ = (
        # Ensures one baseline per (employee_id, feature_name, window_size) and creates a
        # leading index on employee_id in PostgreSQL, avoiding a redundant standalone index.
        UniqueConstraint(
            "employee_id",
            "feature_name",
            "window_size",
            name="uq_behavior_profiles_employee_feature_window",
        ),
    )

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    feature_name = Column(String(64), nullable=False)
    baseline_value = Column(Float, nullable=False)
    std_value = Column(
        Float,
        nullable=False,
        default=0.0,
        server_default=text("0.0"),
    )
    sample_count = Column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
    )
    window_size = Column(
        String(20),
        nullable=False,
        default="daily",
        server_default=text("'daily'"),
    )
    # Always store in UTC; refreshed automatically whenever the baseline row is updated.
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    employee = relationship("Employee", back_populates="behavior_profiles")
