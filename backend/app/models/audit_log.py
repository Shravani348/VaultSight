from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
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


class AuditLog(Base):
    """Security audit trail event.

    NOTE: Audit rows are append-only; application code must never update or delete them.
    """

    __tablename__ = "audit_logs"
    __table_args__ = (
        # Composite index for loading a single analyst's audit history ordered by time.
        Index("ix_audit_logs_user_id_timestamp", "user_id", "timestamp"),
        # Index for filtering audit events by action type.
        Index("ix_audit_logs_action", "action"),
        # Index for time-range audit reports across all users.
        Index("ix_audit_logs_timestamp", "timestamp"),
    )

    id = Column(BigInteger, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    action = Column(String(64), nullable=False)
    target_type = Column(String(50), nullable=True)
    target_id = Column(String(64), nullable=True)
    details = Column(
        JSONB,
        nullable=False,
        default=dict,
        server_default=text("'{}'::jsonb"),
    )
    ip_address = Column(String(45), nullable=True)
    # Always store in UTC; records when the audited event occurred.
    timestamp = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    user = relationship("User", back_populates="audit_logs")
