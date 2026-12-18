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
    Text,
    func,
    text,
)
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_CASE_STATUSES = ("open", "in_progress", "closed")
ALLOWED_CASE_RESOLUTIONS = (
    "confirmed_threat",
    "false_positive",
    "benign_explained",
    "inconclusive",
)


class InvestigationCase(Base):
    """Analyst investigation case tracking triage, notes, and resolution for an alert."""

    __tablename__ = "investigation_cases"
    __table_args__ = (
        # Restricts case workflow status to valid lifecycle states.
        CheckConstraint(
            "status IN ('open', 'in_progress', 'closed')",
            name="ck_investigation_cases_status",
        ),
        # Allows NULL while open/in_progress, or one of the four allowed resolution outcomes.
        CheckConstraint(
            "resolution IS NULL OR resolution IN ("
            "'confirmed_threat', "
            "'false_positive', "
            "'benign_explained', "
            "'inconclusive'"
            ")",
            name="ck_investigation_cases_resolution",
        ),
        # Enforces that closed cases always record both a resolution and a closed_at timestamp.
        CheckConstraint(
            "status <> 'closed' OR (resolution IS NOT NULL AND closed_at IS NOT NULL)",
            name="ck_investigation_cases_closed_requires_resolution",
        ),
        # Index for listing all cases assigned to a specific analyst.
        Index("ix_investigation_cases_assigned_to", "assigned_to"),
        # Index for filtering and listing cases by workflow status (e.g., open cases).
        Index("ix_investigation_cases_status", "status"),
    )

    id = Column(BigInteger, primary_key=True)
    # Unique constraint enforces one investigation case per alert and creates its own index.
    alert_id = Column(
        BigInteger,
        ForeignKey("alerts.id"),
        nullable=False,
        unique=True,
    )
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    status = Column(
        String(30),
        nullable=False,
        default="open",
        server_default=text("'open'"),
    )
    resolution = Column(String(30), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )
    # Always store in UTC; refreshed automatically when case details or status change.
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )
    # Always store in UTC; populated when the case is closed.
    closed_at = Column(DateTime(timezone=True), nullable=True)

    alert = relationship("Alert", back_populates="investigation_case")
    assignee = relationship(
        "User",
        back_populates="investigation_cases",
        foreign_keys=[assigned_to],
    )
