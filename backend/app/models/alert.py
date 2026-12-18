from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Index,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_ALERT_SEVERITIES = ("Low", "Medium", "High", "Critical")
ALLOWED_ALERT_STATUSES = ("open", "investigating", "resolved", "false_positive")


class Alert(Base):
    """Prioritized security alert generated from a scored risk assessment."""

    __tablename__ = "alerts"
    __table_args__ = (
        # Restricts alert severity to the four supported priority tiers.
        CheckConstraint(
            "severity IN ('Low', 'Medium', 'High', 'Critical')",
            name="ck_alerts_severity",
        ),
        # Restricts alert workflow status to the valid investigation states.
        CheckConstraint(
            "status IN ('open', 'investigating', 'resolved', 'false_positive')",
            name="ck_alerts_status",
        ),
        # Index for filtering and listing alerts by workflow status (e.g., open alerts).
        Index("ix_alerts_status", "status"),
        # Index for sorting and prioritizing alerts by severity.
        Index("ix_alerts_severity", "severity"),
        # Index for ordering alerts chronologically to show the newest alerts first.
        Index("ix_alerts_created_at", "created_at"),
    )

    id = Column(BigInteger, primary_key=True)
    # Unique constraint enforces one alert per risk assessment and creates its own index.
    assessment_id = Column(
        BigInteger,
        ForeignKey("risk_assessments.id"),
        nullable=False,
        unique=True,
    )
    severity = Column(String(20), nullable=False)
    status = Column(
        String(30),
        nullable=False,
        default="open",
        server_default=text("'open'"),
    )
    title = Column(String(255), nullable=False)
    summary = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )
    # Always store in UTC; refreshed automatically when alert status or details change.
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    assessment = relationship("RiskAssessment", back_populates="alert")
    investigation_case = relationship(
        "InvestigationCase",
        back_populates="alert",
        uselist=False,
    )
