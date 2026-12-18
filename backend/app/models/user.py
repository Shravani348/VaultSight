from datetime import datetime, timezone

from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Integer, String, func, text
from sqlalchemy.orm import relationship

from app.database.connection import Base

ALLOWED_USER_ROLES = ("analyst", "admin")


class User(Base):
    """Application user account for VaultSight analysts and administrators."""

    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "role IN ('analyst', 'admin')",
            name="ck_users_role",
        ),
    )

    id = Column(Integer, primary_key=True)
    # Indexed for fast user lookup by email during authentication and uniqueness checks.
    email = Column(String(255), unique=True, index=True, nullable=False)
    # Store only a cryptographic password hash; never store plaintext passwords.
    password_hash = Column(String(255), nullable=False)
    role = Column(
        String(50),
        nullable=False,
        default="analyst",
        server_default=text("'analyst'"),
    )
    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
    )
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
    )

    investigation_cases = relationship(
        "InvestigationCase",
        back_populates="assignee",
        foreign_keys="InvestigationCase.assigned_to",
    )
    audit_logs = relationship("AuditLog", back_populates="user")
